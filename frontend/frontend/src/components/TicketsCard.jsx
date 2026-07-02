import {

Ticket,

ExternalLink,

CheckCircle2,

Clock3,

User

}

from "lucide-react";

const PRI={

urgent:"badge-red",

high:"badge-red",

medium:"badge-amber",

low:"badge-green"

};

export default function TicketsCard({tickets}){

return(

<div className="card">

<div className="card-header">

<div className="card-title">

<Ticket size={18}/>

Approved Tickets

</div>

<span className="badge-pill badge-green">

Synced

</span>

</div>

<p

style={{

marginBottom:25,

color:"var(--text-muted)"

}}

>

{tickets.length} issues successfully created in Plane.

</p>

{

tickets.map(ticket=>(

<div

key={ticket.Ticket_ID}

className="plane-ticket"

>

<div className="ticket-top">

<div>

<div className="ticket-number">

{ticket.Ticket_ID}

</div>

<div className="ticket-name">

{ticket.Task}

</div>

</div>

<span

className={`badge-pill ${PRI[ticket.Priority]||"badge-blue"}`}

>

{ticket.Priority}

</span>

</div>

<div className="ticket-bottom">

<div className="ticket-owner">

<User size={14}/>

{ticket.Assignee}

</div>

<div className="ticket-status">

<Clock3 size={14}/>

{ticket.Status}

</div>

<div>

<span className="badge-pill badge-purple">

{ticket.Tokens} AC

</span>

</div>

</div>

{

ticket.Acceptance_Criteria&&(

<div className="ticket-ac">

{

ticket.Acceptance_Criteria

.split("\n")

.filter(Boolean)

.map((c,i)=>(

<div

key={i}

className="ticket-ac-item"

>

<CheckCircle2 size={14}/>

{

c.replace(/^[-•*]\s*/,"")

}

</div>

))

}

</div>

)

}

{

ticket.Plane_URL&&(

<a

href={ticket.Plane_URL}

target="_blank"

rel="noreferrer"

className="plane-link"

>

Open in Plane

<ExternalLink size={15}/>

</a>

)

}

</div>

))

}

</div>

);

}