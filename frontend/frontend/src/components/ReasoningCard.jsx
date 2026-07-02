import {

Brain,

ChevronRight

}

from "lucide-react";

export default function ReasoningCard({team}){

const entries=

Object.entries(team)

.filter(([,r])=>r&&r.length);

return(

<div className="card">

<div className="card-header">

<div className="card-title">

<Brain size={18}/>

AI Reasoning

</div>

</div>

{

entries.map(([task,recs])=>{

const best=recs[0];

return(

<div

className="reason-card"

key={task}

>

<div className="reason-title">

{task}

</div>

{

Array.isArray(best.Reasoning)

?

best.Reasoning.map((r,i)=>(

<div

className="reason-line"

key={i}

>

<ChevronRight size={15}/>

{r}

</div>

))

:

<div

className="reason-line"

>

<ChevronRight size={15}/>

{best.Reasoning}

</div>

}

</div>

);

})

}

</div>

);

}
