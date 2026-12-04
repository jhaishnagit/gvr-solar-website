import React from 'react';
import {Link, Navigate, useParams} from 'react-router-dom';
import {PortalSidebar} from '../layouts/PortalSidebar';
import {customerExplore, exploreResources} from '../config/customerNavigation';
import {Cards} from '../components/Cards';
import {Sections} from '../components/Sections';
import {Contact} from './Contact';
export function CustomerExplore(){
  const {section}=useParams();
  const resource=exploreResources[section];
  if(!Object.hasOwn(exploreResources,section))return <Navigate to="/customer" replace/>;
  const label=customerExplore.find(([key])=>key===section)[1];
  return <div className="workspace"><PortalSidebar admin={false} modules={['profile','addresses','enquiries','projects','reviews']} resource={section} base="/customer"/><main><div className="portal-top"><span>Customer portal / {label} <small className="release-tag">v1.9</small></span><Link to="/">View website ↗</Link></div><h1>{label}</h1><Sections code={resource}/>{resource==='contact'?<Contact/>:<Cards resource={resource} completedOnly={section==='completed-projects'}/>}</main></div>;
}
