import {useState, useEffect, useCallback, useRef} from 'react';
import {api} from '../api/client';
export function useData(path) {
  const [data, setData] = useState([]);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(true);
  const generation = useRef(0);
  const reload = useCallback(async () => {
    const id = ++generation.current;
    setError(''); setLoading(true);
    try { const result = await api(path); if (id === generation.current) setData(result); }
    catch (e) { if (id === generation.current) setError(e.message); }
    finally { if (id === generation.current) setLoading(false); }
  }, [path]);
  useEffect(() => { setData([]); reload(); return () => { generation.current++; }; }, [reload]);
  return {data, error, loading, reload};
}
