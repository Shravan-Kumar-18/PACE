import{

Mic,

Brain,

CheckSquare,

Users,

Ticket

}

from"lucide-react";

const STEPS=[

["Whisper",Mic],

["Summary",Brain],

["Tasks",CheckSquare],

["Team AI",Users],

["Plane",Ticket]

];

export default function ProcessingTimeline(){

return(

<div className="timeline-modern">

{

STEPS.map(([label,Icon],i)=>(

<div

className="timeline-node"

key={i}

>

<div className="timeline-circle">

<Icon size={18}/>

</div>

<div>

<strong>{label}</strong>

<p>Completed</p>

</div>

</div>

))

}

</div>

);

}