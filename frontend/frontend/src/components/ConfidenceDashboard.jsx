import { Target } from "lucide-react";
export default function ConfidenceDashboard({ team }) {
  const items = Object.entries(team)
    .map(([task, recs]) => ({ task, emp: recs?.[0]?.Employee, conf: recs?.[0]?.Confidence || 0 }))
    .filter(i => i.emp);
  const avg = items.length ? Math.round(items.reduce((s, i) => s + i.conf, 0) / items.length) : 0;
  return (
    <div className="card">
      <div className="card-header">
        <div className="card-title"><Target size={16} /> Confidence scores</div>
        <span className="badge-pill badge-blue">avg {avg}%</span>
      </div>
      <table className="pace-table">
        <thead>
          <tr><th>Task</th><th>Assigned to</th><th>Score</th><th style={{ width: 90 }}>Grade</th></tr>
        </thead>
        <tbody>
          {items.map((item, i) => (
            <tr key={i}>
              <td style={{ color: "var(--text-main)", fontWeight: 500 }}>{item.task}</td>
              <td style={{ color: "var(--text-sub)" }}>{item.emp}</td>
              <td>
                <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
                  <div style={{ width: 90, height: 5, background: "var(--bar-track)", borderRadius: 10, overflow: "hidden" }}>
                    <div style={{ width: `${item.conf}%`, height: "100%", borderRadius: 10, background: item.conf >= 80 ? "var(--stat-accent3)" : item.conf >= 60 ? "var(--stat-accent4)" : "#ef4444" }} />
                  </div>
                  <span style={{ fontSize: 12.5, color: "var(--text-muted)" }}>{item.conf}%</span>
                </div>
              </td>
              <td>
                <span className={`badge-pill ${item.conf >= 80 ? "badge-green" : item.conf >= 60 ? "badge-amber" : "badge-red"}`}>
                  {item.conf >= 80 ? "High" : item.conf >= 60 ? "Medium" : "Low"}
                </span>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
