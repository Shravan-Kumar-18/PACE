import {
    CheckSquare,
    Users,
    Ticket,
    CalendarClock
} from "lucide-react";

export default function StatsBar({

    taskCount,

    teamCount,

    ticketCount

}){

    const stats=[

        {
            title:"Tasks",
            value:taskCount,
            subtitle:"Extracted",
            icon:<CheckSquare size={22}/>
        },

        {
            title:"Team",
            value:teamCount,
            subtitle:"Recommended",
            icon:<Users size={22}/>
        },

        {
            title:"Tickets",
            value:ticketCount,
            subtitle:"Ready",
            icon:<Ticket size={22}/>
        },

        {
            title:"Sprint",
            value:"4W",
            subtitle:"Estimated",
            icon:<CalendarClock size={22}/>
        }

    ];

    return(

        <div className="stats-grid">

            {

                stats.map((item,index)=>(

                    <div

                        className="stat-card"

                        key={index}

                    >

                        <div className="stat-top">

                            <div className="stat-icon">

                                {item.icon}

                            </div>

                            <div>

                                <div className="stat-title">

                                    {item.title}

                                </div>

                                <div className="stat-sub">

                                    {item.subtitle}

                                </div>

                            </div>

                        </div>

                        <div className="stat-number">

                            {item.value}

                        </div>

                    </div>

                ))

            }

        </div>

    );

}
