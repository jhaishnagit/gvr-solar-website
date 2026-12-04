import React from 'react';
import {Link} from 'react-router-dom';
import {title} from '../config/site';
export function Dashboard({data}) {
 return <div className="cards">{Object.entries(data).map(([key,value])=><article key={key}><h3>{title(key)}</h3><strong className="metric">{value}</strong><p><Link to={'/admin/'+(['photos','videos'].includes(key)?'media':key)}>Manage →</Link></p></article>)}</div>;
}
