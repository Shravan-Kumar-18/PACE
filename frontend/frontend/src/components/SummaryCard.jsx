import { FileText } from "lucide-react";
export default function SummaryCard({ summary }) {
  return (
    <div className="card" style={{ height: "100%" }}>
      <div className="card-header">
        <div className="card-title"><FileText size={16} /> Meeting summary</div>
      </div>
      <div className="prose-text">{summary || "No summary yet."}</div>
    </div>
  );
}
