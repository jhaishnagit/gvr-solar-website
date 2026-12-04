import React from 'react';
import {Routes, Route, Navigate} from 'react-router-dom';
import {PublicLayout} from '../layouts/PublicLayout';
import {Home} from "../pages/Home";
import {PublicPage} from "../pages/PublicPage";
import {Auth} from "../pages/Auth";
import {CustomerExplore} from '../pages/CustomerExplore';
import {Workspace} from "../pages/Workspace";
import {session} from '../api/client';
function Protected({admin=false, explore=false}) {
  return session()?.role === (admin?'ADMIN':'CUSTOMER') ? <div className="portal-shell">{explore?<CustomerExplore/>:<Workspace admin={admin}/>}</div> : <Navigate replace to={admin?'/admin/login':'/login'}/>;
}
export function AppRoutes(){return <Routes><Route path="/admin/login" element={<Auth mode="admin"/>}/><Route path="/admin/:module?" element={<Protected admin/>}/><Route path="/customer/explore/:section" element={<Protected explore/>}/><Route path="/customer/:module?" element={<Protected/>}/><Route element={<PublicLayout/>}><Route index element={<Home/>}/>{['login','register','forgot','reset'].map(mode=><Route key={mode} path={'/'+mode} element={<Auth mode={mode}/>}/>)}<Route path="/:page" element={<PublicPage/>}/></Route></Routes>}
