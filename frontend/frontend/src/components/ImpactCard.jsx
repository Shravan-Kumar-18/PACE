import {

Activity,

TrendingUp

}

from "lucide-react";

export default function ImpactCard({

impact

}){

if(

!impact ||

Object.keys(impact).length===0

)

return null;

return(

<div className="card">

<div className="card-header">

<div className="card-title">

<Activity size={18}/>

Project Impact

</div>

<span

className={`badge-pill ${

impact.impact_level==="High"

?

"badge-red"

:

impact.impact_level==="Medium"

?

"badge-amber"

:

"badge-green"

}`}

>

{impact.impact_level}

</span>

</div>

<div className="summary-grid">

<div>

<div className="summary-value">

{impact.impact_score}

</div>

<div className="summary-label">

Impact Score

</div>

</div>

<div>

<div className="summary-value">

{impact.impacts?.length||0}

</div>

<div className="summary-label">

Factors

</div>

</div>

</div>

<div
style={{
marginTop:20
}}
>

{

impact.impacts?.map((item,index)=>(

<div

key={index}

className="reason-line"

>

<TrendingUp size={15}/>

{item}

</div>

))

}

</div>

</div>

);

}