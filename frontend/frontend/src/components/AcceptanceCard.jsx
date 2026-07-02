import {
    ShieldCheck,
    CheckCircle2
} from "lucide-react";

export default function AcceptanceCard({ criteria }) {

    if (!criteria || criteria.length === 0)
        return null;

    return (

        <div className="card">

            <div className="card-header">

                <div className="card-title">

                    <ShieldCheck size={18} />

                    Acceptance Criteria

                </div>

                <span className="badge-pill badge-green">

                    {criteria.length} Tasks

                </span>

            </div>

            {

                criteria.map((item,index)=>{

                    const lines=item.Acceptance_Criteria
                        .split("\n")
                        .filter(Boolean);

                    return(

                        <div
                            key={index}
                            className="criteria-card"
                        >

                            <div className="criteria-title">

                                {item.Task}

                            </div>

                            {

                                lines.map((line,i)=>(

                                    <div
                                        key={i}
                                        className="criteria-item"
                                    >

                                        <CheckCircle2
                                            size={16}
                                        />

                                        {

                                            line
                                            .replace(/^[-•*]\s*/,"")

                                        }

                                    </div>

                                ))

                            }

                        </div>

                    );

                })

            }

        </div>

    );

}