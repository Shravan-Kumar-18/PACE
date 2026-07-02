import {
    Users,
    Award,
    Briefcase,
    Star
} from "lucide-react";

export default function TeamCard({ team }) {

    const entries = Object.entries(team).filter(
        ([, r]) => r && r.length > 0
    );

    return (

        <div className="card">

            <div className="card-header">

                <div className="card-title">

                    <Users size={18}/>

                    AI Team Recommendations

                </div>

                <span className="badge-pill badge-blue">

                    {entries.length} Assignments

                </span>

            </div>

            {

                entries.map(([task,recs])=>{

                    const best=recs[0];

                    const initials=best.Employee
                        .split(" ")
                        .map(n=>n[0])
                        .join("")
                        .substring(0,2)
                        .toUpperCase();

                    return(

                        <div
                            className="employee-card"
                            key={task}
                        >

                            <div className="employee-left">

                                <div className="employee-avatar">

                                    {initials}

                                </div>

                                <div>

                                    <div className="employee-name">

                                        {best.Employee}

                                    </div>

                                    <div className="employee-task">

                                        {task}

                                    </div>

                                    <div className="employee-tags">

                                        <span>

                                            <Briefcase size={12}/>

                                            Recommended

                                        </span>

                                        <span>

                                            <Award size={12}/>

                                            AI Selected

                                        </span>

                                    </div>

                                </div>

                            </div>

                            <div className="employee-right">

                                <div className="confidence-ring">

                                    <Star size={14}/>

                                    {best.Confidence || 0}%

                                </div>

                            </div>

                        </div>

                    );

                })

            }

        </div>

    );

}