export const session = () => JSON.parse(sessionStorage.getItem('gvr-session') || 'null');
export async function api(path, method='GET', data) {
  const headers = {};
  if (session()?.token) headers.Authorization = `Bearer ${session().token}`;
  if (data && !(data instanceof FormData)) headers['Content-Type']='application/json';
  const response = await fetch('/api'+path,{method,headers,body:data instanceof FormData?data:data?JSON.stringify(data):undefined});
  const raw = await response.text();
  let result = {};
  if(raw){try{result=JSON.parse(raw);}catch{throw new Error(`Invalid server response (HTTP ${response.status})`);}}
  if(!raw && response.ok && response.status!==204) throw new Error('Empty server response');
  if (!response.ok) throw new Error(result.message || result.msg || `Request failed (HTTP ${response.status})`);
  return result;
}
