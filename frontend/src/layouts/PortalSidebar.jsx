import {Brand} from '../components/Brand';
import React from 'react';
import {Link, useNavigate} from 'react-router-dom';
import {api} from '../api/client';
import {customerExplore} from '../config/customerNavigation';
import {title} from '../config/site';
export function PortalSidebar({admin, modules, resource, base}) {
 const navigate=useNavigate();
 return <aside><Link className="portal-brand" to="/"><Brand/></Link><h2>{admin?'Admin CMS':'My account'}</h2>{modules.map(m=><Link className={m===resource?'selected':''} key={m} to={base+'/'+m}>{m==='media'?'Photos & videos':m==='gallery'?'Gallery publishing':title(m)}</Link>)}{!admin&&<><h2>Explore GVR Solar</h2>{customerExplore.map(([key,label])=><Link key={key} className={resource===key?'selected':''} to={'/customer/explore/'+key}>{label}</Link>)}</>}<Link to="/">← Back to website</Link><button onClick={async()=>{try{await api('/auth/logout','POST');}finally{sessionStorage.removeItem('gvr-session');navigate('/');}}}>Logout</button><small className="portal-version">Version 1.9</small></aside>;
}
