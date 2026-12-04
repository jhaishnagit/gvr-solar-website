import React, {useState, useEffect} from 'react';
import {api} from '../api/client';
import {Form} from '../components/Form';
export function Contact(){const [message,setMessage]=useState('');return <><p> #228, Lotus Towers, Sivalayam St, Moghalrajpuram, Vijayawada – 520010 · <a href="tel:+919177127878">+91 91771 27878</a> · <a href="tel:+918662491952">0866-2491952</a> · <a href="mailto:gvrsolar2013@gmail.com">gvrsolar2013@gmail.com</a> · <a href="mailto:raghuram_gv@hotmail.com">raghuram_gv@hotmail.com</a></p><Form fields={['customer_name','mobile_number','email','enquiry_type','message']} button="Send enquiry" onSave={async data=>{const r=await api('/public/enquiries','POST',data);setMessage('Enquiry received: '+r.reference);}}/><p role="status">{message}</p></>}
