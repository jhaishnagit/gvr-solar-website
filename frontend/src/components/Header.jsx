import {Brand} from './Brand';
import React, {useState, useEffect} from 'react';
import {Link} from 'react-router-dom';
import {session} from '../api/client';
import {labels} from '../config/site';

export function Header(){
 const [open,setOpen]=useState(false);
 return <header><Link className="brand" to="/" onClick={()=>setOpen(false)}><Brand/></Link><button className="menu-toggle" aria-label="Toggle navigation" aria-expanded={open} onClick={()=>setOpen(!open)}>☰</button><nav className={open?'nav-open':''}>{Object.entries(labels).map(([k,v])=><Link key={k} onClick={()=>setOpen(false)} to={k==='home'?'/':'/'+k}>{v}</Link>)}</nav><Link className="button login-link" to={session()?.role==='ADMIN'?'/admin':session()?'/customer':'/login'}>{session()?.role==='ADMIN'?'Admin dashboard':session()?'My account':'Login'} ↗</Link></header>
}
