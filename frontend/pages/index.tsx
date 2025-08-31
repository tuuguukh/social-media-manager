import { useEffect, useState } from "react";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

type ScheduledPost = {
  id: number;
  platform: string;
  text: string;
  scheduled_for: string;
  status: string;
};

export default function Home() {
  const [posts, setPosts] = useState<ScheduledPost[]>([]);

  useEffect(() => {
    fetch(`${API_BASE}/api/posts/`, { credentials: "include" })
      .then(r => r.ok ? r.json() : [])
      .then(setPosts)
      .catch(() => {});
  }, []);

  return (
    <main style={{ padding: 24, fontFamily: "sans-serif" }}>
      <h1>Social Media Manager (Starter)</h1>
      <p>
        Backend running at: <code>{API_BASE}</code>
      </p>
      <h2>Scheduled Posts</h2>
      {posts.length === 0 ? <p>No posts yet (or not authenticated).</p> : (
        <ul>
          {posts.map(p => (
            <li key={p.id}>
              <strong>{p.platform}</strong> — {p.text.slice(0, 50)}... — 
              <em> {new Date(p.scheduled_for).toLocaleString()}</em> — {p.status}
            </li>
          ))}
        </ul>
      )}
    </main>
  );
}
