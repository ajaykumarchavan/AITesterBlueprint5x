import React, { useState, useEffect } from 'react';
import { createRoot } from 'react-dom/client';
import './style.css';

const api = async (url, body) => {
  const r = await fetch(url, body ? { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) } : {});
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(d.error || `Request failed (${r.status})`);
  return d;
};

function Main() {
  const [key, setKey] = useState('');
  const [state, setState] = useState({ status: 'empty' });
  const go = async (e) => {
    e.preventDefault();
    if (state.status === 'loading') return;
    setState({ status: 'loading' });
    try { setState({ status: 'ok', ...(await api('/api/testplan', { issueKey: key.trim() })) }); }
    catch (err) { setState({ status: 'error', error: err.message }); }
  };
  return (
    <div className="card">
      <div className="reply">
        {state.status === 'empty' && <p className="muted">Enter a JIRA ticket ID below to generate a test plan.</p>}
        {state.status === 'loading' && <p className="muted">Fetching JIRA issue and generating test plan…</p>}
        {state.status === 'error' && <p className="err">{state.error}</p>}
        {state.status === 'ok' && <><p className="muted">Source: {state.source}</p><pre>{state.plan}</pre></>}
      </div>
      <form onSubmit={go} className="row">
        <input value={key} onChange={(e) => setKey(e.target.value)} placeholder="Prompt (JIRA Ticket) e.g. QA-123" />
        <button disabled={state.status === 'loading' || !key.trim()}>Generate</button>
      </form>
    </div>
  );
}

function Settings() {
  const [s, setS] = useState(null);
  const [msg, setMsg] = useState({});
  useEffect(() => { api('/api/settings').then(setS).catch((e) => setMsg({ load: e.message })); }, []);
  if (!s) return <div className="card">{msg.load || 'Loading…'}</div>;
  const set = (k) => (e) => setS({ ...s, [k]: e.target.value });
  const save = async () => { try { setS(await api('/api/settings', s)); setMsg({ save: 'Saved.' }); } catch (e) { setMsg({ save: e.message }); } };
  const test = (what) => async () => {
    setMsg({ [what]: 'Testing…' });
    try { setS(await api('/api/settings', s)); const r = await api('/api/test/' + what, {}); setMsg({ [what]: '✅ ' + r.message }); }
    catch (e) { setMsg({ [what]: '❌ ' + e.message }); }
  };
  return (
    <>
      <div className="card">
        <h3>JIRA Connection</h3>
        <input placeholder="URL" value={s.jiraBaseUrl} onChange={set('jiraBaseUrl')} />
        <input placeholder="Email" value={s.jiraEmail} onChange={set('jiraEmail')} />
        <input type="password" placeholder={s.jiraTokenSet ? 'Token (saved – leave blank to keep)' : 'Token'} value={s.jiraToken || ''} onChange={set('jiraToken')} />
        <div><button onClick={test('jira')}>Test Connection</button> <span>{msg.jira}</span></div>
      </div>
      <div className="card">
        <h3>LLM Configuration</h3>
        <label><input type="radio" checked={s.provider === 'ollama'} onChange={() => setS({ ...s, provider: 'ollama' })} /> 1. Ollama Connection</label>
        <input placeholder="Ollama URL" value={s.ollamaUrl} onChange={set('ollamaUrl')} />
        <input placeholder="Ollama model" value={s.ollamaModel} onChange={set('ollamaModel')} />
        <label><input type="radio" checked={s.provider === 'groq'} onChange={() => setS({ ...s, provider: 'groq' })} /> 2. <a href="https://groq.com" target="_blank" rel="noreferrer">Groq.com</a> (API Key)</label>
        <input type="password" placeholder={s.groqKeySet ? 'API key (saved – leave blank to keep)' : 'API key'} value={s.groqKey || ''} onChange={set('groqKey')} />
        <input placeholder="Groq model" value={s.groqModel} onChange={set('groqModel')} />
        <div><button onClick={test('llm')}>Test {s.provider === 'ollama' ? 'Local LLM' : 'Groq.com'}</button> <span>{msg.llm}</span></div>
      </div>
      <div><button onClick={save}>Save settings</button> <span>{msg.save}</span></div>
    </>
  );
}

function App() {
  const [page, setPage] = useState('main');
  return (
    <div className="app">
      <nav><b>Test Plan Generator</b>
        <button className={page === 'main' ? 'on' : ''} onClick={() => setPage('main')}>Main</button>
        <button className={page === 'settings' ? 'on' : ''} onClick={() => setPage('settings')}>Settings</button></nav>
      {page === 'main' ? <Main /> : <Settings />}
    </div>
  );
}
createRoot(document.getElementById('root')).render(<App />);
