import { CheckSquare } from "lucide-react";
export default function TasksCard({ tasks }) {
  const rows = (tasks || "").split("\n").filter(r => r.includes("Task:"));
  return (
    <div className="card">
      <div className="card-header">
        <div className="card-title"><CheckSquare size={16} /> Extracted tasks</div>
        <span className="badge-pill badge-blue">{rows.length} tasks</span>
      </div>
      <table className="pace-table">
        <thead>
          <tr><th style={{ width: 60 }}>#</th><th>Task</th><th>Owner</th><th style={{ width: 100 }}>Status</th></tr>
        </thead>
        <tbody>
          {rows.map((row, i) => {
            const parts = row.split("|");
            const task  = parts[0].replace("Task:", "").trim();
            const owner = parts[1]?.replace("Owner:", "").trim();
            return (
              <tr key={i}>
                <td style={{ fontFamily: "monospace", fontSize: 12, color: "var(--text-dim)" }}>T-{i + 1}</td>
                <td style={{ fontWeight: 600, color: "var(--text-main)" }}>{task}</td>
                <td style={{ color: "var(--text-muted)" }}>{owner || "—"}</td>
                <td><span className="badge-pill badge-amber">Open</span></td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
