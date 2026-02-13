import { useEffect, useState } from 'react';
import api from '../services/api';
import CapsuleCard from '../components/CapsuleCard';

export default function DashboardPage() {
  const [capsules, setCapsules] = useState([]);
  const [form, setForm] = useState({ title: '', subject_name: '', subject_status: 'living', consent_confirmed: false });
  const [error, setError] = useState('');

  const loadCapsules = async () => {
    try {
      const { data } = await api.get('/capsules/');
      setCapsules(data);
      setError('');
    } catch {
      setError('Login required to load capsules.');
    }
  };

  useEffect(() => {
    loadCapsules();
  }, []);

  const createCapsule = async (e) => {
    e.preventDefault();
    await api.post('/capsules/', { ...form, privacy_level: 'private' });
    setForm({ title: '', subject_name: '', subject_status: 'living', consent_confirmed: false });
    loadCapsules();
  };

  return (
    <div className="container">
      <h2>Dashboard</h2>
      <p className="notice">Freemium: basic usage is free, premium unlocks advanced AI and larger storage.</p>
      <form onSubmit={createCapsule} className="stack">
        <input placeholder="Capsule title" value={form.title} onChange={(e) => setForm({ ...form, title: e.target.value })} required />
        <input placeholder="Person name" value={form.subject_name} onChange={(e) => setForm({ ...form, subject_name: e.target.value })} required />
        <select value={form.subject_status} onChange={(e) => setForm({ ...form, subject_status: e.target.value })}>
          <option value="living">Living</option>
          <option value="deceased">Deceased</option>
        </select>
        <label>
          <input
            type="checkbox"
            checked={form.consent_confirmed}
            onChange={(e) => setForm({ ...form, consent_confirmed: e.target.checked })}
          />
          I confirm consent/privacy rights and understand AI outputs are speculative.
        </label>
        <button type="submit">Create Capsule</button>
      </form>
      {error && <p>{error}</p>}
      <div className="grid">{capsules.map((c) => <CapsuleCard key={c.id} capsule={c} />)}</div>
    </div>
  );
}
