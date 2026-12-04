import React from 'react';
import {Link} from 'react-router-dom';
import {Media} from './Media';
export function featureList(value){
  if(Array.isArray(value)) return value.filter(x=>typeof x==='string'&&x.trim());
  if(typeof value==='string'){try{const parsed=JSON.parse(value);if(Array.isArray(parsed))return featureList(parsed);}catch{}return value.split(/\r?\n/).map(x=>x.trim()).filter(Boolean);}
  return [];
}
export function ServiceCard({service,admin=false,onEdit,onDelete,busy=false}){
  const media=service.attachments||service.images||[];
  return <article className="service-card">
    {media.length>0&&<div className="service-cover"><Media media={media[0]}/></div>}
    <div className="service-body"><div className="service-kicker">SOLAR SOLUTIONS {admin&&<span>{service.publish_status} · {service.is_active?'Active':'Inactive'}</span>}</div>
    <h3>{service.service_name}</h3><p className="service-subtitle">{service.short_description}</p>
    <p className="service-description">{service.description}</p>
    <ul className="service-features">{featureList(service.features).map((f,i)=><li key={i}><span aria-hidden="true">✓</span>{f}</li>)}</ul>
    {media.length>1&&<div className="attachment-grid">{media.slice(1).map((m,i)=><Media key={m.id??i} media={m}/>)}</div>}
    {admin?<><small>Slug: {service.slug} · Order: {service.display_order}</small><div className="actions"><button disabled={busy} onClick={onEdit}>Edit</button><button disabled={busy} className="danger-button" onClick={onDelete}>Delete</button></div></>:<Link className="service-enquire" to="/contact">Enquire now →</Link>}
    </div></article>;
}
