"use client";

import { useMemo, useState } from "react";

const API = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

async function postJSON(path: string, body: any) {
  const res = await fetch(`${API}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) throw new Error(`${path} failed: ${res.status}`);
  return res.json();
}

export default function Page() {
  const [ingestPath, setIngestPath] = useState("/data/tng.csv");
  const [brief, setBrief] = useState("Write a cold-open scene about a first-contact anomaly.");
  const [out, setOut] = useState<any>(null);
  const [err, setErr] = useState<string | null>(null);

  const pretty = useMemo(() => (out ? JSON.stringify(out, null, 2) : ""), [out]);

  return (
    <main style={{ padding: 24, fontFamily: "system-ui" }}>
      <h1 style={{ fontSize: 22, marginBottom: 12 }}>TNG Narrative OS (Mini Demo)</h1>

      <section style={{ display: "grid", gap: 12, maxWidth: 900 }}>
        <div style={{ padding: 12, border: "1px solid #ddd", borderRadius: 10 }}>
          <h2 style={{ fontSize: 16 }}>1) Ingest</h2>
          <input
            style={{ width: "100%", padding: 8, marginTop: 8 }}
            value={ingestPath}
            onChange={(e) => setIngestPath(e.target.value)}
          />
          <button
            style={{ marginTop: 8, padding: "8px 12px" }}
            onClick={async () => {
              setErr(null);
              try {
                const r = await postJSON("/ingest", { path: ingestPath });
                setOut(r);
              } catch (e: any) {
                setErr(e.message);
              }
            }}
          >
            Run Ingest
          </button>
        </div>

        <div style={{ padding: 12, border: "1px solid #ddd", borderRadius: 10 }}>
          <h2 style={{ fontSize: 16 }}>2) Demo Run (Blueprint → Validate)</h2>
          <textarea
            style={{ width: "100%", padding: 8, marginTop: 8, minHeight: 80 }}
            value={brief}
            onChange={(e) => setBrief(e.target.value)}
          />
          <button
            style={{ marginTop: 8, padding: "8px 12px" }}
            onClick={async () => {
              setErr(null);
              try {
                const r = await postJSON("/demo/run", { brief, k: 8 });
                setOut(r);
              } catch (e: any) {
                setErr(e.message);
              }
            }}
          >
            Run Demo
          </button>
        </div>

        {err && (
          <div style={{ padding: 12, border: "1px solid #f99", borderRadius: 10 }}>
            <b>Error:</b> {err}
          </div>
        )}

        {out && (
          <pre style={{ padding: 12, border: "1px solid #ddd", borderRadius: 10, overflowX: "auto" }}>
            {pretty}
          </pre>
        )}
      </section>
    </main>
  );
}
