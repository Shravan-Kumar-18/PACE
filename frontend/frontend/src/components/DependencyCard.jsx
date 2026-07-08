import {

GitBranch,

Link2

}

from "lucide-react";

export default function DependencyCard({

dependency

}){

if(

!dependency ||

Object.keys(dependency).length===0

)

return null;

const affected=

dependency.affected_tasks || [];

return(

<div className="card">

<div className="card-header">

<div className="card-title">

<GitBranch size={18}/>

Dependency Analysis

</div>

<span className="badge-pill badge-purple">

{affected.length} Linked

</span>

</div>

<div className="employee-task">

Selected Task

</div>

<div
style={{
fontWeight:700,
marginBottom:18
}}
>

{dependency.task}

</div>

{

affected.length===0

?

<p>

No downstream dependencies detected.

</p>

:

affected.map((task,index)=>(

<div

key={index}

className="criteria-item"

>

<Link2 size={15}/>

{task}

</div>

))

}

</div>

);

}