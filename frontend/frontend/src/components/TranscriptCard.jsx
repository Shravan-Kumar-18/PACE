import { Mic } from "lucide-react";
export default function TranscriptCard({ transcript }) {
  return (
    <div className="card" style={{ height: "100%" }}>
      <div className="card-header">
        <div className="card-title"><Mic size={16} /> Cleaned transcript</div>
      </div>
      <div className="prose-text" style={{ maxHeight: 420, overflowY: "auto" }}>
        {transcript || "No transcript yet."}
      </div>
    </div>
  );
}
