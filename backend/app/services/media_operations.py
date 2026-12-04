import uuid
from pathlib import Path
from flask import request, abort, send_from_directory, current_app
from PIL import Image
from ..models import db, table
from .. import repositories as r, services as s

def public_media(mid):
    t = table('media_files_t')
    m = r.one('media_files_t', t.c.media_id == mid, t.c.visibility == 'PUBLIC', t.c.upload_status == 'READY', *s.active('media_files_t'))
    return {'url': '/api/media/' + str(mid), 'type': m['media_type']} if m else None

def upload():
    user = s.actor('ADMIN')
    f = request.files.get('file')
    if not f:
        abort(400, 'Select a file')
    ext = Path(f.filename).suffix.lower()
    folder = Path(current_app.config['UPLOAD_FOLDER'])
    folder.mkdir(parents=True, exist_ok=True)
    path = uuid.uuid4().hex + ext
    target = folder / path
    if ext in ('.jpg', '.jpeg', '.png', '.webp'):
        try:
            image = Image.open(f.stream)
            image.verify()
            f.stream.seek(0)
            image = Image.open(f.stream)
            image.thumbnail((2400, 2400))
            image.convert('RGB').save(target.with_suffix('.jpg'), 'JPEG')
            target = target.with_suffix('.jpg')
            path = target.name
        except Exception:
            abort(400, 'Invalid image')
        kind = 'IMAGE'
        mime = 'image/jpeg'
    elif ext == '.mp4':
        if f.stream.read(12)[4:8] != b'ftyp':
            abort(400, 'Invalid MP4')
        f.stream.seek(0)
        f.save(target)
        kind = 'VIDEO'
        mime = 'video/mp4'
    else:
        abort(400, 'Use JPG, PNG, WebP or MP4')
    try:
        row = r.create('media_files_t', dict(media_type=kind, source_type='UPLOAD', title=f.filename, original_filename=f.filename, storage_bucket='local', storage_path=path, mime_type=mime, file_size_bytes=target.stat().st_size, visibility='PUBLIC', upload_status='READY', uploaded_by=user['user_id']))
        s.audit(user, 'media', 'UPLOAD', row['media_id'])
        published = request.form.get('publish_gallery') == 'true'
        if published:
            gallery = r.create('gallery_items_t', dict(media_id=row['media_id'], title=(request.form.get('gallery_title') or Path(f.filename).stem)[:250], publish_status='PUBLISHED', created_by=user['user_id']))
            s.audit(user, 'gallery', 'POST', gallery['gallery_item_id'])
        db.session.commit()
    except Exception:
        target.unlink(missing_ok=True)
        raise
    return ({'id': row['media_id'], 'published': published}, 201)

def media(key):
    t = table('media_files_t')
    row = r.one('media_files_t', t.c.media_id == key, t.c.visibility == 'PUBLIC', t.c.upload_status == 'READY', *s.active('media_files_t'))
    if not row or row['source_type'] != 'UPLOAD':
        abort(404)
    return send_from_directory(current_app.config['UPLOAD_FOLDER'], row['storage_path'], mimetype=row['mime_type'], conditional=True)
