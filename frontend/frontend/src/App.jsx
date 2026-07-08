import { useState, useEffect } from "react";
import {
  Upload, LayoutDashboard, FileText, Users, CheckSquare,
  Ticket, BarChart2, BrainCircuit, Wifi, ChevronRight,
  Zap, Sparkles, Sun, Moon
} from "lucide-react";

import AudioUploader      from "./components/AudioUploader";
import StatsBar           from "./components/StatsBar";
import ProcessingTimeline from "./components/ProcessingTimeline";
import SummaryCard        from "./components/SummaryCard";
import TranscriptCard     from "./components/TranscriptCard";
import TasksCard          from "./components/TasksCard";
import TeamCard           from "./components/TeamCard";
import ReasoningCard      from "./components/ReasoningCard";
import AcceptanceCard     from "./components/AcceptanceCard";
import WorkloadChart      from "./components/WorkloadChart";
import AIInsights         from "./components/AIInsights";
import ConfidenceDashboard from "./components/ConfidenceDashboard";
import ApprovalQueue      from "./components/ApprovalQueue";
import TicketsCard        from "./components/TicketsCard";
import ExecutiveSnapshot  from "./components/ExecutiveSnapshot";
import ProjectHealth      from "./components/ProjectHealth";
import Footer             from "./components/Footer";
import SprintPlanningCard from "./components/SprintPlanningCard";
import DependencyCard from "./components/DependencyCard";
import ImpactCard from "./components/ImpactCard";
import ExecutiveDecisionCard from "./components/ExecutiveDecisionCard";
import "./App.css";

const NAV = [
  { id: "upload",   icon: Upload,          label: "Upload meeting" },
  { id: "overview", icon: LayoutDashboard,  label: "Overview" },
  { id: "summary",  icon: FileText,         label: "Summary" },
  { id: "tasks",    icon: CheckSquare,      label: "Tasks" },
  { id: "team",     icon: Users,            label: "Team" },
  { id: "tickets",  icon: Ticket,           label: "Tickets" },
  { id: "insights", icon: BarChart2,        label: "Insights" },
];

const PAGE_TITLES = {
  upload:   "Upload meeting",
  overview: "Overview",
  summary:  "Summary & transcript",
  tasks:    "Extracted tasks",
  team:     "Team recommendations",
  tickets:  "Tickets & approval",
  insights: "Insights",
};

export default function App() {
  const [darkMode, setDarkMode]           = useState(true);
  const [activePage, setActivePage]       = useState("upload");
  const [summary, setSummary]             = useState("");
  const [tasks, setTasks]                 = useState("");
  const [team, setTeam]                   = useState({});
  const [tickets, setTickets]             = useState([]);
  const [approvedTickets, setApprovedTickets] = useState([]);
  const [transcript, setTranscript]       = useState("");
  const [acceptanceCriteria, setAcceptanceCriteria] = useState([]);
  const [generatedTickets, setGeneratedTickets] = useState([]);
  const [sprint, setSprint] = useState({});
  const [dependency, setDependency] = useState({});
  const [impact, setImpact] = useState({});
  const [executive, setExecutive] = useState({});

  useEffect(() => {
    document.body.className = darkMode ? "dark" : "light";
  }, [darkMode]);
  const handleMeetingProcessed = (data) => {

  console.log("========== FULL RESPONSE ==========");
  console.log(data);
  console.log("========== TICKETS ==========");
  console.log(data.tickets);

  setTranscript(data.cleaned_transcript);
  setSummary(data.summary);
  setTasks(data.tasks);
  setTeam(data.recommendations);
  setAcceptanceCriteria(data.acceptance_criteria);
  setTickets(data.generated_tickets || []);
  setGeneratedTickets(data.generated_tickets || []);
  setSprint(data.sprint_plan || {});
  setDependency(data.dependency_analysis || {});
  setImpact(data.impact_analysis || {});
  setExecutive(data.executive_decision || {});
  setApprovedTickets([]);
  setActivePage("overview");
};


  const taskCount   = tasks ? tasks.split("\n").filter(l => l.includes("Task:")).length : 0;
  const teamCount   = Object.keys(team).length;
  const ticketCount = tickets.length;
  const approveTask = async (ticket) => {

  try {

    const response = await fetch(

      "http://127.0.0.1:8000/approval/approve",

      {

        method: "POST",

        headers: {

          "Content-Type": "application/json"

        },

        body: JSON.stringify(ticket)

      }

    );

    const data = await response.json();

    if (data.success) {

      setApprovedTickets(prev => [

        ...prev,

        {

          Ticket_ID: data.ticket.ticket_id,

          Task: data.ticket.summary,

          Priority: data.ticket.priority,

          Assignee: data.ticket.assignee,

          Acceptance_Criteria:

            data.ticket.acceptance_criteria.join("\n"),

          Plane_URL: data.ticket.plane_url,

          Status: data.ticket.status,

          Tokens: data.ticket.story_points

        }

      ]);

    }

  }

  catch (err) {

    console.error(err);

    alert("Unable to create Plane ticket.");

  }

};
  const rejectTask = (ticket) => {

  console.log(

    "Rejected",

    ticket.summary

  );

};
  const today = new Date().toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric" });
  const hasData = !!summary;

  const renderPage = () => {
    if (activePage === "upload") return (
      <div className="hero">

    <div className="hero-left">

        <span className="hero-tag">

            AI Powered Sprint Planning

        </span>

        <h1>

            Transform meetings into

            actionable work.

        </h1>

        <p>

            Upload a meeting recording and let
            PACE automatically generate
            executive summaries,
            tasks,
            employee assignments,
            acceptance criteria
            and Plane tickets.

        </p>

        <div className="hero-features">

            <div>✓ Whisper Transcription</div>

            <div>✓ LLM Summarization</div>

            <div>✓ AI Task Extraction</div>

            <div>✓ Team Recommendation</div>

            <div>✓ Plane Integration</div>

        </div>

    </div>

    <div className="hero-right">

        <AudioUploader
            onProcessComplete={handleMeetingProcessed}
        />

    </div>

</div>
    );

    if (!hasData) return (
      <div style={{ textAlign: "center", padding: "80px 20px" }}>
        <BrainCircuit size={48} style={{ color: "var(--text-dim)", margin: "0 auto 16px", display: "block" }} />
        <p style={{ color: "var(--text-muted)", fontSize: 14 }}>
          No meeting processed yet — upload a recording to begin.
        </p>
        <button className="btn btn-primary" style={{ marginTop: 20 }} onClick={() => setActivePage("upload")}>
          <Upload size={15} /> Upload meeting
        </button>
      </div>
    );
    if (activePage === "overview")
  return (

    <>

      <ProcessingTimeline/>

      <StatsBar
        taskCount={taskCount}
        teamCount={teamCount}
        ticketCount={ticketCount}
      />

      <div className="grid-2">

        <ExecutiveSnapshot

          taskCount={taskCount}

          teamCount={teamCount}

          ticketCount={ticketCount}

          team={team}

        />

        <ProjectHealth

          team={team}

        />

      </div>
      <div className="grid-2">

    <SprintPlanningCard
        sprint={sprint}
    />

    <ExecutiveDecisionCard
        executive={executive}
    />

</div>

<div className="grid-2">

    <WorkloadChart
        team={team}
    />

    <ImpactCard
        impact={impact}
    />

</div>

<div className="grid-2">

    <AIInsights
        team={team}
    />

    <DependencyCard
        dependency={dependency}
    />

</div>
    </>

);

    if (activePage === "summary") return (
      <div className="grid-2">
        <SummaryCard summary={summary} />
        <TranscriptCard transcript={transcript} />
      </div>
    );

    if (activePage === "tasks") return <TasksCard tasks={tasks} />;

    if (activePage === "team") return (
      <>
        <div className="grid-2">
          <TeamCard team={team} />
          <ReasoningCard team={team} />
        </div>
        <ConfidenceDashboard team={team} />
      </>
    );

    if (activePage === "tickets") return (
      <>
        <AcceptanceCard criteria={acceptanceCriteria} />
        <ApprovalQueue tickets={generatedTickets} onApprove={approveTask} onReject={rejectTask} />
        <TicketsCard tickets={approvedTickets}
        onTicketsUpdated={(createdTickets) => {
        console.log("Plane tickets created:", createdTickets);
        }}
        />
      </>
    );

    if (activePage === "insights") return (
      <div className="grid-2">
        <WorkloadChart team={team} />
        <AIInsights team={team} />
      </div>
    );
  };

  return (
    <div className="app-shell">
      {/* ── Sidebar ── */}
      <aside className="sidebar">
        <div className="sidebar-logo">

          {/* Floating decorative icons */}
          <div className="float-icon fi1" aria-hidden="true">
            <BrainCircuit size={14} style={{ color: "#60a5fa" }} />
          </div>
          <div className="float-icon fi2" aria-hidden="true">
            <Zap size={11} style={{ color: "#a78bfa" }} />
          </div>
          <div className="float-icon fi3" aria-hidden="true">
            <Sparkles size={12} style={{ color: "#60a5fa" }} />
          </div>

          {/* Dark/Light toggle */}
          <button className="toggle-btn" onClick={() => setDarkMode(!darkMode)} aria-label="Toggle light/dark mode">
            {darkMode ? <Sun size={14} /> : <Moon size={14} />}
          </button>

          {/* Brand */}
          <div className="logo-title">PACE</div>
          <div className="logo-sub">Project Automation & Coordination Engine</div>
        </div>

        <nav className="sidebar-nav">
          <div className="nav-label">Workspace</div>
          {NAV.map(({ id, icon: Icon, label }) => (
            <button
              key={id}
              className={`nav-item ${activePage === id ? "active" : ""}`}
              onClick={() => setActivePage(id)}
            >
              <Icon size={16} />
              {label}
              {activePage === id && (
                <ChevronRight size={13} style={{ marginLeft: "auto", opacity: 0.5 }} />
              )}
            </button>
          ))}
        </nav>

        <div className="sidebar-status">
          <span className="dot" />
          AI Pipeline Online
          <div style={{ marginTop: 6, fontSize: 11, color: "var(--text-dim)" }}>{today}</div>
        </div>
      </aside>

      {/* ── Main ── */}
      <div className="main-content">
        <header className="topbar">
          <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
            <BrainCircuit size={18} style={{ color: "#3b82f6" }} />
            <span className="page-title">{PAGE_TITLES[activePage]}</span>
          </div>
          <div className="topbar-right">
            {hasData && (
              <>
                <span className="badge-pill badge-blue">{taskCount} tasks</span>
                <span className="badge-pill badge-green">{teamCount} members</span>
                <span className="badge-pill badge-purple">{approvedTickets.length} approved</span>
              </>
            )}
            <span style={{ display: "flex", alignItems: "center", gap: 5, color: "var(--text-muted)" }}>
              <Wifi size={13} /> Backend is Live
            </span>
          </div>
        </header>

        <main className="page-body">{renderPage()}</main>

        <Footer />
      </div>
    </div>
  );
}
