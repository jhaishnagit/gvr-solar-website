import React, {useState, useEffect} from 'react';
import {api} from '../api/client';
import {title} from '../config/site';
import {useData} from '../hooks/useData';
import {Media} from './Media';
export function ReferencePicker({field,value,onChange,resource}){
 const mapping={media_id:'media',customer_id:'customers',project_id:'projects',service_id:'services',product_id:'products',page_id:'pages',news_id:'news',category_id:resource==='news'?'news-categories':'categories'};
 const {data,error,reload}=useData('/admin/'+mapping[field]+'?limit=100');
 const [busy,setBusy]=useState(false),[uploadError,setUploadError]=useState('');
 return <><select value={value??''} onChange={e=>onChange(e.target.value)}><option value="">Select {title(field.replace('_id',''))}</option>{data.map(x=><option key={x[field]} value={x[field]}>{x.title||x.customer_name||x.project_name||x.service_name||x.product_name||x.page_name||x.category_name||x[field]}</option>)}</select>{field==='media_id'&&<><input type="file" accept="image/jpeg,image/png,image/webp,video/mp4" disabled={busy} onChange={async e=>{const file=e.target.files[0];if(!file)return;setBusy(true);setUploadError('');try{const f=new FormData();f.append('file',file);const result=await api('/admin/upload','POST',f);onChange(result.id);reload();}catch(err){setUploadError(err.message);}finally{setBusy(false);}}}/>{busy&&<small>Uploading…</small>}{value&&<Media media={{url:'/api/media/'+value,type:data.find(x=>String(x.media_id)===String(value))?.media_type}}/>}</>}{(error||uploadError)&&<small className="error">{error||uploadError}</small>}</>;
}
