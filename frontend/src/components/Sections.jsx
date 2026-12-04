import React, {useState, useEffect} from 'react';
import {title} from '../config/site';
import {useData} from '../hooks/useData';
import {Media} from './Media';
export function Sections({code}){const pages=useData('/public/pages'),sections=useData('/public/sections');const ids=pages.data.filter(x=>x.page_code.toLowerCase()===code).map(x=>x.id);return sections.data.filter(x=>ids.includes(x.page_id)).sort((a,b)=>a.display_order-b.display_order).map(x=><article key={x.id}><h2>{x.title}</h2><p>{x.subtitle}</p><p>{x.content}</p><Media media={x.media}/></article>)}
