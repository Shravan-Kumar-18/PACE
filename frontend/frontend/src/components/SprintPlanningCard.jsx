import {
  CalendarClock,
  CheckCircle2,
  AlertTriangle
} from "lucide-react";

export default function SprintPlanningCard({ sprint }) {

  if (!sprint || Object.keys(sprint).length === 0)
    return null;

  const risk = sprint.risk?.risk_level || "Unknown";

  const remaining =
    sprint.capacity?.remaining ?? "-";

  const timeline =
    sprint.timeline?.estimated_days ?? "-";

  return (

    <div className="card">

      <div className="card-header">

        <div className="card-title">

          <CalendarClock size={18}/>

          Sprint Planning

        </div>

        <span
          className={`badge-pill ${
            sprint.decision === "Current Sprint"
              ? "badge-green"
              : "badge-amber"
          }`}
        >

          {sprint.decision}

        </span>

      </div>

      <div className="summary-grid">

        <div>

          <div className="summary-value">

            {sprint.current_sprint}

          </div>

          <div className="summary-label">

            Current

          </div>

        </div>

        <div>

          <div className="summary-value">

            {sprint.recommended_sprint}

          </div>

          <div className="summary-label">

            Recommended

          </div>

        </div>

        <div>

          <div className="summary-value">

            {remaining}

          </div>

          <div className="summary-label">

            Remaining SP

          </div>

        </div>

        <div>

          <div className="summary-value">

            {timeline}

          </div>

          <div className="summary-label">

            Days

          </div>

        </div>

      </div>

      <div
        style={{
          marginTop:20,
          display:"flex",
          alignItems:"center",
          gap:10
        }}
      >

        {

          risk==="Low"

          ?

          <CheckCircle2 size={18} color="#22c55e"/>

          :

          <AlertTriangle size={18} color="#f59e0b"/>

        }

        Risk Level : <strong>{risk}</strong>

      </div>

    </div>

  );

}