import {

Activity,

ShieldCheck,

CircleAlert

}

from "lucide-react";

export default function ProjectHealth({team}){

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

const healthy=avg>=75;

return(

<div className="card">

<div className="card-header">

<div className="card-title">

<Activity size={18}/>

AI Project Health

</div>

</div>

<div className="health-box">

{

healthy

?

<ShieldCheck size={52}/>

:

<CircleAlert size={52}/>

}

<div className="health-title">

{

healthy

?

"Healthy Sprint"

:

"Needs Attention"

}

</div>

<div className="health-desc">

PACE has analysed workload,

skills,

availability,

confidence and

ticket readiness.

</div>

</div>

</div>

);

}