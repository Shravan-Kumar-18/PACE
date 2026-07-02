import { useState,useRef} from "react";
import { UploadCloud, FileAudio, Loader2, CheckCircle, ExternalLink, AlertCircle } from "lucide-react";

const PRI_CLS = { urgent: "badge-red", high: "badge-amber", medium: "badge-blue", low: "badge-green" };

export default function AudioUploader({ onProcessComplete }) {
  const [file, setFile]           = useState(null);
  const [loading, setLoading]     = useState(false);
  const [drag, setDrag]           = useState(false);
  const [step, setStep]           = useState("");
  const [planeTickets, setPlaneTickets] = useState([]);
  const [planeConnected, setPlaneConnected] = useState(null);
  const fileInputRef = useRef(null);
  const STEPS = [
    "Transcribing audio with Whisper...",
    "Generating meeting summary...",
    "Extracting tasks from transcript...",
    "Recommending team members...",
    "Creating Plane issues...",
  ];

  const handleFile = (f) => { if (f) { setFile(f); setPlaneTickets([]); setStep(""); } };
  const onDrop = (e) => { e.preventDefault(); setDrag(false); handleFile(e.dataTransfer.files[0]); };

  const handleUpload = async () => {
    if (!file) return alert("Please choose a meeting recording.");
    setLoading(true);
    setPlaneTickets([]);
    let si = 0;
    setStep(STEPS[0]);
    const t = setInterval(() => { si = Math.min(si + 1, STEPS.length - 1); setStep(STEPS[si]); }, 4000);
    const fd = new FormData();
    fd.append("file", file);
    try {
      const res  = await fetch("http://127.0.0.1:8000/process-meeting-audio", { method: "POST", body: fd });
      const data = await res.json();
      clearInterval(t);
      setStep("Complete ✓");
      onProcessComplete(data);
      if (data.plane_tickets) { setPlaneTickets(data.plane_tickets); setPlaneConnected(data.plane_connected); }
    } catch {
      clearInterval(t);
      setStep("");
      alert("Unable to process meeting. Check the backend is running on port 8000.");
    } finally { setLoading(false); }
  };

  return (
    <div>
      <div className="card upload-card">
        <div>

<div className="upload-title">

Process Meeting Recording

</div>

<div className="upload-sub">

Upload a Microsoft Teams,

Zoom

or Google Meet recording.

PACE will automatically

transcribe,

clean,

summarize,

extract tasks,

recommend employees,

generate acceptance criteria

and prepare Plane tickets.

</div>

</div>
        <input
  ref={fileInputRef}
  type="file"
  accept=".wav,.mp3,.m4a,.mp4,.mov,.mkv"
  style={{ display: "none" }}
  onChange={(e) => handleFile(e.target.files[0])}
/>
        <div
          className={`upload-zone ${drag ? "drag-active" : ""}`}
          onClick={() => fileInputRef.current?.click()}
          onDragEnter={() => setDrag(true)}
          onDragLeave={() => setDrag(false)}
          onDragOver={e => e.preventDefault()}
          onDrop={onDrop}
        >
          <div className="upload-icon">

<UploadCloud/>

</div>

<h2>

Drag & Drop Meeting Recording

</h2>

<p>

Supports

WAV,

MP3

and M4A recordings.

The complete AI workflow

usually finishes in under

30 seconds.

</p>

<div className="upload-actions">

<button
type="button"
className="btn btn-ghost"
onClick={(e) =>{
  e.stopPropagation();
 fileInputRef.current?.click()}}
>

Browse File

</button>

<button
type="button"
className="btn btn-primary"
onClick={handleUpload}
disabled={!file || loading}
>

{loading ? "Processing..." : "Start AI Pipeline"}

</button>

</div>
        </div>

{file && (
  <div
    className="file-pill"
    style={{
      marginTop: 28,
      padding: "18px 22px",
      borderRadius: 18,
      display: "flex",
      alignItems: "center",
      gap: 18,
      background: "var(--row)",
      border: "1px solid var(--divider)",
    }}
  >
    <div
      style={{
        width: 56,
        height: 56,
        borderRadius: 16,
        background: "rgba(59,130,246,.12)",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        flexShrink: 0,
      }}
    >
      <FileAudio size={28} color="#3b82f6" />
    </div>

    <div style={{ flex: 1 }}>
      <div
        style={{
          fontWeight: 700,
          fontSize: 16,
          color: "var(--text-main)",
        }}
      >
        {file.name}
      </div>

      <div
        style={{
          marginTop: 4,
          fontSize: 13,
          color: "var(--text-muted)",
        }}
      >
        {(file.size / 1024 / 1024).toFixed(2)} MB • Ready for AI Processing
      </div>
    </div>

    <div
      style={{
        padding: "8px 14px",
        borderRadius: 999,
        background: "rgba(34,197,94,.12)",
        color: "#22c55e",
        fontWeight: 600,
        fontSize: 12,
      }}
    >
      ✓ Ready
    </div>
  </div>
)}
        {loading && step && (
  <div
    className="loading-step"
    style={{
      marginTop: 28,
      padding: 20,
      borderRadius: 16,
      background: "rgba(59,130,246,.08)",
      fontWeight: 600,
      display: "flex",
      alignItems: "center",
      gap: 12,
    }}
  >
    <Loader2 size={18} className="spin" />
    <span>{step}</span>
  </div>
)}
{!loading && step === "Complete ✓" && (
  <div
    className="loading-step"
    style={{
      marginTop: 28,
      padding: 20,
      borderRadius: 16,
      background: "rgba(34,197,94,.10)",
      color: "#22c55e",
      display: "flex",
      alignItems: "center",
      gap: 12,
      fontWeight: 600,
    }}
  >
    <CheckCircle size={18} />
    <span>Meeting processed successfully. Dashboard updated.</span>
  </div>
)}

        
      </div>

      {planeTickets.length > 0 && (
        <div className="card">
          <div className="card-header">
            <div className="card-title">
              <CheckCircle size={16} style={{ color: "var(--stat-accent3)" }} />
              Plane issues created
            </div>
            {!planeConnected && (
              <span className="badge-pill badge-amber" style={{ display: "flex", alignItems: "center", gap: 5 }}>
                <AlertCircle size={11} /> Demo mode
              </span>
            )}
          </div>
          <p style={{ fontSize: 13, color: "var(--text-muted)", marginBottom: 20 }}>
            {planeTickets.length} issue{planeTickets.length !== 1 ? "s" : ""}{" "}
            {planeConnected ? "pushed to your Plane project" : "generated in demo mode — add PLANE_API_TOKEN to connect"}
          </p>

          {planeTickets.map((tk, i) => (
            <div className="ticket-card" key={i}>
              <div className="ticket-id">{tk.Ticket_ID}</div>
              <div className="ticket-title">{tk.Task}</div>
              <div className="ticket-meta">
                <span className={`badge-pill ${PRI_CLS[tk.Priority] || "badge-blue"}`}>{tk.Priority}</span>
                <span className="badge-pill badge-purple">{tk.Tokens} pts</span>
                <span style={{ fontSize: 13, color: "var(--text-muted)" }}>👤 {tk.Assignee}</span>
                {tk.Plane_URL && (
                  <a href={tk.Plane_URL} target="_blank" rel="noreferrer"
                    style={{ fontSize: 13, color: "var(--accent)", display: "flex", alignItems: "center", gap: 4 }}>
                    Open in Plane <ExternalLink size={12} />
                  </a>
                )}
              </div>
              {tk.Acceptance_Criteria && (
                <div style={{ marginTop: 12, fontSize: 12.5, color: "var(--text-muted)", borderTop: "1px solid var(--divider)", paddingTop: 12, lineHeight: 1.7, whiteSpace: "pre-wrap" }}>
                  {tk.Acceptance_Criteria}
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
