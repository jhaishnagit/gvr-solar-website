import hashlib, uuid, os
from pathlib import Path
from flask import Blueprint, request, abort, send_from_directory, current_app
from sqlalchemy import update
from PIL import Image
from .models import db, table
from . import repositories as r, services as s
from .resources import RESOURCES, PUBLIC
api=Blueprint('api',__name__,url_prefix='/api')

def body():
    data=request.get_json()
    if not isinstance(data,dict): abort(400,'Expected JSON object')
    return data

def paging():
    return dict(limit=min(100,max(1,request.args.get('limit',50,type=int))),offset=max(0,request.args.get('offset',0,type=int)))

@api.post('/auth/register')
def register(): return {'id':s.register(body())},201

@api.post('/auth/login')
def login(): return s.login(body(),'CUSTOMER')

@api.post('/auth/admin/login')
def admin_login(): return s.login(body(),'ADMIN')

@api.post('/auth/logout')
def logout():
    from flask_jwt_extended import get_jwt
    s.actor(); r.change('auth_sessions_t',get_jwt()['sid'],{'revoked_at':s.now()}); db.session.commit(); return {'ok':True}

@api.post('/auth/forgot')
def forgot(): s.reset_request(body()); return {'message':'If the account exists, a reset code was sent.'}

@api.post('/auth/reset')
def reset():
    data=body(); t=table('verification_tokens_t')
    token=r.one('verification_tokens_t',t.c.token_hash==hashlib.sha256(str(data.get('token','')).encode()).hexdigest(),t.c.purpose=='PASSWORD_RESET',t.c.consumed_at.is_(None),t.c.expires_at>s.now())
    if not token: abort(400,'Invalid or expired code')
    count=db.session.execute(update(t).where(t.c.token_id==token['token_id'],t.c.consumed_at.is_(None)).values(consumed_at=s.now())).rowcount
    if not count: abort(400,'Code already used')
    r.change('users_t',token['user_id'],{'password_hash':s.password(data.get('password')),'password_changed_at':s.now()})
    sessions=table('auth_sessions_t'); db.session.execute(update(sessions).where(sessions.c.user_id==token['user_id']).values(revoked_at=s.now())); db.session.commit(); return {'ok':True}

def public_media(mid):
    t=table('media_files_t'); m=r.one('media_files_t',t.c.media_id==mid,t.c.visibility=='PUBLIC',t.c.upload_status=='READY',*s.active('media_files_t'))
    return {'url':'/api/media/'+str(mid),'type':m['media_type']} if m else None

@api.get('/public/<resource>')
def public(resource):
    if resource=='reviews':
        t=table('customer_reviews_t'); result=[]
        for row in r.rows('customer_reviews_t',t.c.review_status=='APPROVED',*s.active('customer_reviews_t'),**paging()):
            result.append({k:row[k] for k in ('review_id','rating','review_title','review_text','admin_reply')})
        return result
    if resource not in PUBLIC: abort(404)
    name,fields=RESOURCES[resource]; t=table(name); conditions=s.active(name)
    if 'publish_status' in t.c: conditions.append(t.c.publish_status=='PUBLISHED')
    if 'is_active' in t.c: conditions.append(t.c.is_active.is_(True))
    if resource=='projects': conditions.append(t.c.project_status=='COMPLETED')
    if resource=='settings': conditions.append(t.c.is_public.is_(True))
    if resource=='sections':
        p=table('website_pages_t'); conditions.append(t.c.page_id.in_(db.select(p.c.page_id).where(p.c.publish_status=='PUBLISHED',p.c.deleted_at.is_(None))))
    result=[]
    for row in r.rows(name,*conditions,**paging()):
        item={k:v for k,v in row.items() if k in fields.split() and k not in ('customer_id','admin_remarks','installation_address_id')}
        item['id']=row[list(t.primary_key.columns)[0].name]
        if row.get('media_id'): item['media']=public_media(row['media_id'])
        if resource in ('services','products','projects','news'):
            mapping={'services':'service','products':'product','projects':'project','news':'news'}[resource]; mt=table(mapping+'_media_t'); item['images']=[m for link in r.rows(mapping+'_media_t',mt.c[mapping+'_id']==item['id']) if (m:=public_media(link['media_id']))]
        result.append(item)
    return result

@api.post('/public/enquiries')
def enquiry():
    data=body(); user=s.actor(optional=True); customer=s.customer(user) if user else None
    name=str(data.get('customer_name','')).strip()
    if not name or not data.get('message'): abort(400,'Name and message are required')
    row=r.create('customer_enquiries_t',dict(enquiry_number='ENQ-'+uuid.uuid4().hex[:16],customer_id=customer['customer_id'] if customer else None,customer_name=name,mobile_number=s.mobile(data.get('mobile_number')),email=s.email(data['email']) if data.get('email') else None,enquiry_type=data.get('enquiry_type'),message=str(data['message'])[:5000]))
    db.session.commit(); return {'reference':row['enquiry_number']},201

@api.route('/admin/<resource>',methods=['GET','POST'])
@api.route('/admin/<resource>/<int:key>',methods=['PATCH','DELETE'])
def admin(resource,key=None):
    user=s.actor('ADMIN')
    if resource not in RESOURCES: abort(404)
    name,_=RESOURCES[resource]; t=table(name); pk=list(t.primary_key.columns)[0]
    if request.method=='GET': return r.rows(name,*s.active(name),**paging())
    if resource=='audit' or (resource in ('reviews','media') and request.method=='POST'): abort(405)
    data=s.clean(resource,body()) if request.method!='DELETE' else {}
    if resource=='customers' and 'contact_mobile' in data: data['contact_mobile']=s.mobile(data['contact_mobile'])
    if request.method=='POST':
        if resource=='customers': data.setdefault('customer_code',uuid.uuid4().hex)
        if resource=='enquiries': data['enquiry_number']='ENQ-'+uuid.uuid4().hex[:16]
        if 'created_by' in t.c: data['created_by']=user['user_id']
        key=r.create(name,data)[pk.name]
    else:
        old=r.one(name,pk==key,*s.active(name))
        if not old: abort(404)
        if request.method=='DELETE':
            if 'deleted_at' in t.c: r.change(name,key,{'deleted_at':s.now()})
            elif 'is_active' in t.c: r.change(name,key,{'is_active':False})
            else: r.remove(name,key)
            if resource=='customers' and old.get('user_id'): r.change('users_t',old['user_id'],{'account_status':'INACTIVE'})
        else:
            if 'updated_by' in t.c: data['updated_by']=user['user_id']
            if resource=='reviews': data.update(moderated_by=user['user_id'],moderated_at=s.now())
            if resource=='enquiries' and data.get('enquiry_status',old['enquiry_status'])!=old['enquiry_status']:
                r.create('enquiry_status_history_t',dict(enquiry_id=key,old_status=old['enquiry_status'],new_status=data['enquiry_status'],changed_by=user['user_id'],remarks=data.get('admin_remarks')))
            if data: r.change(name,key,data)
    s.audit(user,resource,request.method,key); db.session.commit(); return {'id':key}

@api.route('/customer/<resource>',methods=['GET','POST','PATCH'])
@api.route('/customer/<resource>/<int:key>',methods=['PATCH','DELETE'])
def customer(resource,key=None):
    user=s.actor('CUSTOMER'); profile=s.customer(user); cid=profile['customer_id']
    if resource=='profile':
        if request.method=='GET': return {k:profile[k] for k in ('customer_name','contact_email','contact_mobile','alternate_mobile','business_name')}
        if request.method!='PATCH': abort(405)
        data={k:v for k,v in body().items() if k in ('customer_name','alternate_mobile','business_name')}
        if data: r.change('customer_profiles_t',cid,data)
        db.session.commit(); return {'ok':True}
    if resource not in ('addresses','reviews','projects','enquiries'): abort(404)
    name=RESOURCES[resource][0]; t=table(name); pk=list(t.primary_key.columns)[0]
    if request.method=='GET': return r.rows(name,t.c.customer_id==cid,*s.active(name),**paging())
    if resource not in ('addresses','reviews'): abort(405)
    data=body() if request.method!='DELETE' else {}
    data={k:v for k,v in data.items() if k in (('rating','review_title','review_text') if resource=='reviews' else RESOURCES['addresses'][1].split()) and k!='customer_id'}
    if resource=='reviews': data.update(review_status='PENDING',admin_reply=None)
    if request.method=='POST': r.create(name,dict(data,customer_id=cid))
    else:
        if not r.one(name,pk==key,t.c.customer_id==cid,*s.active(name)): abort(404)
        r.change(name,key,{'deleted_at':s.now()} if request.method=='DELETE' else data)
    db.session.commit(); return {'ok':True}

@api.post('/admin/upload')
def upload():
    user=s.actor('ADMIN'); f=request.files.get('file')
    if not f: abort(400,'Select a file')
    ext=Path(f.filename).suffix.lower(); folder=Path(current_app.config['UPLOAD_FOLDER']); folder.mkdir(parents=True,exist_ok=True)
    path=uuid.uuid4().hex+ext; target=folder/path
    if ext in ('.jpg','.jpeg','.png','.webp'):
        try:
            image=Image.open(f.stream); image.verify(); f.stream.seek(0); image=Image.open(f.stream); image.thumbnail((2400,2400)); image.convert('RGB').save(target.with_suffix('.jpg'),'JPEG'); target=target.with_suffix('.jpg'); path=target.name
        except Exception: abort(400,'Invalid image')
        kind='IMAGE'; mime='image/jpeg'
    elif ext=='.mp4':
        if f.stream.read(12)[4:8]!=b'ftyp': abort(400,'Invalid MP4')
        f.stream.seek(0); f.save(target); kind='VIDEO'; mime='video/mp4'
    else: abort(400,'Use JPG, PNG, WebP or MP4')
    try:
        row=r.create('media_files_t',dict(media_type=kind,source_type='UPLOAD',title=f.filename,original_filename=f.filename,storage_bucket='local',storage_path=path,mime_type=mime,file_size_bytes=target.stat().st_size,visibility='PUBLIC',upload_status='READY',uploaded_by=user['user_id'])); s.audit(user,'media','UPLOAD',row['media_id']); db.session.commit()
    except Exception:
        target.unlink(missing_ok=True); raise
    return {'id':row['media_id']},201

@api.get('/media/<int:key>')
def media(key):
    t=table('media_files_t'); row=r.one('media_files_t',t.c.media_id==key,t.c.visibility=='PUBLIC',t.c.upload_status=='READY',*s.active('media_files_t'))
    if not row or row['source_type']!='UPLOAD': abort(404)
    return send_from_directory(current_app.config['UPLOAD_FOLDER'],row['storage_path'],mimetype=row['mime_type'],conditional=True)
