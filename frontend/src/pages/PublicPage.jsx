import React, {useState, useEffect} from 'react';
import {Link, useParams} from 'react-router-dom';
import {session} from '../api/client';
import {labels} from '../config/site';
import {Cards} from '../components/Cards';
import {Sections} from '../components/Sections';
import {Contact} from './Contact';
export function PublicPage(){const {page}=useParams();if(!labels[page])return <main>Page not found</main>;return <main><span className="eyebrow">GvR Solar Power Pvt Ltd.</span><h1>{labels[page]}</h1><Sections code={page}/>{page==='about'?<p>Established in March 2013, GvR Solar Power Pvt Ltd. is based in Vijayawada, Andhra Pradesh, focusing on residential, commercial and industrial rooftop solar solutions.</p>:page==='contact'?<Contact/>:<Cards resource={page}/ >}{page==='reviews'&&<Link className="button" to={session()?'/customer/reviews':'/login'}>Write a review</Link>}</main>}
