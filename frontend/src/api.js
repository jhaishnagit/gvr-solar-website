export const session = () => JSON.parse(sessionStorage.getItem('gvr-session') || 'null');
export async function api(path, method='GET', data) {
  const headers = {};
  if (session()?.token) headers.Authorization = `Bearer ${session().token}`;
  if (data && !(data instanceof FormData)) headers['Content-Type']='application/json';
  const response = await fetch('/api'+path,{method,headers,body:data instanceof FormData?data:data?JSON.stringify(data):undefined});
  const result = await response.json();
  if (!response.ok) throw new Error(result.message || result.msg || 'Request failed');
  return result;
}
