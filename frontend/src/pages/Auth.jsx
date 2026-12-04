import {Brand} from '../components/Brand';
import React, {useState, useEffect} from 'react';
import {Link, useNavigate} from 'react-router-dom';
import {api, session} from '../api/client';
import {title} from '../config/site';
import {Form} from '../components/Form';
export function Auth({mode}){const navigate=useNavigate(),[message,setMessage]=useState('');const fields=mode==='register'?['full_name','email','mobile_number','password']:mode==='forgot'?['email']:mode==='reset'?['token','password']:['identity','password'];return <main className="auth"><div className="auth-brand"><Brand/></div><h1>{title(mode)}{mode==='admin'?' login':''}</h1><Form key={mode} fields={fields} button={mode==='admin'?'Sign in':title(mode)} onSave={async data=>{const result=await api('/auth/'+(mode==='admin'?'admin/login':mode),'POST',data);if(result.token){sessionStorage.setItem('gvr-session',JSON.stringify(result));navigate(result.role==='ADMIN'?'/admin':'/customer');}else if(mode==='register'||mode==='reset')navigate('/login');else setMessage(result.message);}}/><p>{message}</p><p><Link to="/register">Create account</Link> · <Link to="/forgot">Forgot password</Link> · <Link to="/reset">Reset code</Link></p></main>}
