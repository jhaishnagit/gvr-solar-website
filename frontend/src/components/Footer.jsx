import {Brand} from './Brand';
import React, {useState, useEffect} from 'react';
import {Link} from 'react-router-dom';
import {labels, solarSolutions} from '../config/site';

export function Footer(){return <footer className="site-footer"><div className="footer-grid"><section><Brand/><p>Residential, commercial and industrial solar solutions in Andhra Pradesh.</p></section><section><h3>Explore</h3>{['about','projects','gallery','videos','news','reviews'].map(k=><Link key={k} to={'/'+k}>{labels[k]}</Link>)}</section><section><h3>Solar solutions</h3>{solarSolutions.map(([name])=><Link key={name} to="/services">{name}</Link>)}<Link to="/subsidy">Government subsidy</Link></section><section><h3>Contact us</h3><p>#228, Lotus Towers, Sivalayam St, Moghalrajpuram, Vijayawada – 520010.</p><a href="tel:+919177127878">+91 91771 27878</a><a href="tel:+918662491952">0866-2491952</a><a href="mailto:gvrsolar2013@gmail.com">gvrsolar2013@gmail.com</a><a href="mailto:raghuram_gv@hotmail.com">raghuram_gv@hotmail.com</a></section></div><div className="footer-bottom"><span>© {new Date().getFullYear()} GvR Solar Power Pvt Ltd.</span><Link to="/admin/login">Admin login</Link></div></footer>}
