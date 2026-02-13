import ReactPlayer from 'react-player';

export default function Timeline({ entries = [] }) {
  if (!entries.length) return <p>No entries yet.</p>;

  return (
    <div className="timeline">
      {entries.map((entry) => (
        <div key={entry.id} className="timeline-item">
          <strong>{new Date(entry.event_date).toLocaleDateString()}</strong>
          <h4>{entry.title}</h4>
          <p>{entry.content}</p>
          {entry.media_url && (
            entry.media_url.includes('.mp4') ? (
              <ReactPlayer url={entry.media_url} controls width="100%" />
            ) : (
              <img src={entry.media_url} alt={entry.title} className="media" />
            )
          )}
          <small>AI tags: {entry.ai_tags}</small>
        </div>
      ))}
    </div>
  );
}
