import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import api from '../services/api';
import Timeline from '../components/Timeline';

export default function CapsulePage() {
  const { id } = useParams();
  const [entries, setEntries] = useState([]);
  const [projection, setProjection] = useState(null);
  const [form, setForm] = useState({ entry_type: 'text', title: '', content: '', event_date: '' });

  const loadEntries = async () => {
    const { data } = await api.get(`/capsules/${id}/entries`);
    setEntries(data);
  };

  const loadProjection = async () => {
    const { data } = await api.get(`/capsules/${id}/projection?years=10`);
    setProjection(data);
  };

  useEffect(() => {
    loadEntries();
    loadProjection();
  }, [id]);

  const addEntry = async (e) => {
    e.preventDefault();
    await api.post(`/capsules/${id}/entries`, form);
    setForm({ entry_type: 'text', title: '', content: '', event_date: '' });
    loadEntries();
  };

  return (
    <div className="container">
      <h2>Capsule Timeline</h2>
      <form onSubmit={addEntry} className="stack">
        <input placeholder="Title" value={form.title} onChange={(e) => setForm({ ...form, title: e.target.value })} required />
        <textarea placeholder="Memory details" value={form.content} onChange={(e) => setForm({ ...form, content: e.target.value })} />
        <input type="datetime-local" value={form.event_date} onChange={(e) => setForm({ ...form, event_date: e.target.value })} required />
        <button type="submit">Add Timeline Entry</button>
      </form>
      <Timeline entries={entries} />

      {projection && (
        <div className="projection">
          <h3>Future Self Projection ({projection.years} years)</h3>
          <p>{projection.narrative}</p>
          <small>{projection.disclaimer}</small>
        </div>
      )}
    </div>
  );
}
