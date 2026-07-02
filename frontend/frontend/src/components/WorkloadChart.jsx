import { BarChart2 } from "lucide-react";
const COLORS = ["#3b82f6","#8b5cf6","#22c55e","#f59e0b","#ef4444","#06b6d4","#ec4899","#f97316","#84cc16","#a78bfa"];
export default function WorkloadChart({ team }) {
  const counts = {};
  Object.values(team).forEach(recs => {
    if (recs?.[0]) counts[recs[0].Employee] = (counts[recs[0].Employee] || 0) + 1;
  });
  const max = Math.max(...Object.values(counts), 1);
  return (
    <div className="card">
      <div className="card-header">
        <div className="card-title"><BarChart2 size={16} /> Workload distribution</div>
      </div>
      {Object.entries(counts).map(([name, count], i) => (
        <div className="wl-row" key={name}>
          <div className="wl-name">{name}</div>
          <div className="wl-track">
            <div className="wl-fill" style={{ width: `${(count / max) * 100}%`, background: COLORS[i % COLORS.length] }} />
          </div>
          <div className="wl-count">{count}</div>
        </div>
      ))}
    </div>
  );
}
