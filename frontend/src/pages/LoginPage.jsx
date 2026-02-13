import { useState } from 'react';
import api, { setToken } from '../services/api';

export default function LoginPage() {
  const [email, setEmail] = useState('demo@humancapsule.ai');
  const [password, setPassword] = useState('password123');
  const [mode, setMode] = useState('login');
  const [message, setMessage] = useState('');

  const submit = async (e) => {
    e.preventDefault();
    try {
      const endpoint = mode === 'login' ? '/auth/login' : '/auth/signup';
      const payload = mode === 'login'
        ? { email, password }
        : { email, password, full_name: 'New User' };
      const { data } = await api.post(endpoint, payload);
      setToken(data.access_token);
      setMessage('Success. You can now use the dashboard.');
    } catch (err) {
      setMessage(err?.response?.data?.detail || 'Authentication failed');
    }
  };

  return (
    <div className="container">
      <h2>{mode === 'login' ? 'Login' : 'Sign Up'}</h2>
      <form onSubmit={submit} className="stack">
        <input value={email} onChange={(e) => setEmail(e.target.value)} placeholder="Email" />
        <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} placeholder="Password" />
        <button type="submit">Submit</button>
      </form>
      <button onClick={() => setMode(mode === 'login' ? 'signup' : 'login')}>Switch mode</button>
      <p>{message}</p>
    </div>
  );
}
