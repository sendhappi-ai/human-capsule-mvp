import { Link } from 'react-router-dom';

export default function CapsuleCard({ capsule }) {
  return (
    <div className="card">
      <h3>{capsule.title}</h3>
      <p>Subject: {capsule.subject_name}</p>
      <p>Status: {capsule.subject_status}</p>
      <Link to={`/capsule/${capsule.id}`}>Open timeline</Link>
    </div>
  );
}
