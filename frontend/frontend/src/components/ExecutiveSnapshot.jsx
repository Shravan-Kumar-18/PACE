import { TrendingUp } from "lucide-react";

export default function ExecutiveSnapshot({

taskCount,

teamCount,

ticketCount,

team

}){

const entries=Object.entries(team);

const avg=

entries.length

?

Math.round(

entries.reduce(

(s,[,r])=>

s+(r?.[0]?.Confidence||0),

0

)/entries.length

)

:0;

return(

<div className="card">

<div className="card-header">

<div className="card-title">

<TrendingUp size={18}/>

Executive Summary

</div>

</div>

<div className="summary-grid">

<div>

<div className="summary-value">

{taskCount}

</div>

<div className="summary-label">

Tasks Extracted

</div>

</div>

<div>

<div className="summary-value">

{teamCount}

</div>

<div className="summary-label">

Employees Assigned

</div>

</div>

<div>

<div className="summary-value">

{ticketCount}

</div>

<div className="summary-label">

Tickets Created

</div>

</div>

<div>

<div className="summary-value">

{avg}%

</div>

<div className="summary-label">

Average Confidence

</div>

</div>

</div>

</div>

);

}