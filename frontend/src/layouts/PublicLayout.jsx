import React from 'react';
import {Outlet} from 'react-router-dom';
import {Header} from '../components/Header';
import {Footer} from '../components/Footer';
export function PublicLayout(){return <div className="site-shell"><Header/><div className="route-content"><Outlet/></div><Footer/></div>}
