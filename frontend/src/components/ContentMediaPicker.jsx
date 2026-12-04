import React,{useState} from 'react';
import {api} from '../api/client';
import {Media} from './Media';
export function ContentMediaPicker({value=[],onChange,onBusy}){
 const [busy,setBusy]=useState(false),[error,setError]=useState('');
 return <div className="content-media"><h3>Photos and videos</h3><p>Upload files to attach to this record.</p><input type="file" multiple accept="image/jpeg,image/png,image/webp,video/mp4" disabled={busy} onChange={async e=>{const files=Array.from(e.target.files);setBusy(true);onBusy(true);setError('');const next=[...value];try{for(const file of files){const form=new FormData();form.append('file',file);const result=await api('/admin/upload','POST',form);next.push({id:result.id,type:file.type.startsWith('video/')?'VIDEO':'IMAGE',url:'/api/media/'+result.id});onChange([...next]);}}catch(err){setError(err.message);}finally{setBusy(false);onBusy(false);e.target.value='';}}}/>{busy&&<p>Uploading files…</p>}{error&&<p className="error">{error}</p>}<div className="attachment-grid">{value.map(m=><div key={m.id}><Media media={m}/><button type="button" className="secondary" onClick={()=>onChange(value.filter(x=>x.id!==m.id))}>Remove attachment</button></div>)}</div></div>;
}
