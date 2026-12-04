import React, {useState, useEffect} from 'react';

export function Media({media}){return media?.type==='VIDEO'?<video controls src={media.url}/>:media?<img loading="lazy" src={media.url} alt="Solar project media"/>:null;}
