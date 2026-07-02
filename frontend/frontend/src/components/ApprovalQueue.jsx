import { useState } from "react";
import {
  CheckCircle2,
  XCircle,
  ClipboardList
} from "lucide-react";

export default function ApprovalQueue({

  tickets,

  onApprove,

  onReject

}) {

  const [approved, setApproved] = useState({});

  const [rejected, setRejected] = useState({});

  const doApprove = (ticket) => {

    setApproved(prev => ({

      ...prev,

      [ticket.summary]: true

    }));

    onApprove(ticket);

  };

  const doReject = (ticket) => {

    setRejected(prev => ({

      ...prev,

      [ticket.summary]: true

    }));

    onReject(ticket);

  };

  if (!tickets || tickets.length === 0)

    return null;

  return (

    <div className="card">

      <div className="card-header">

        <div className="card-title">

          <ClipboardList size={16}/>

          Approval Queue

        </div>

        <span className="badge-pill badge-amber">

          {tickets.length} Pending

        </span>

      </div>

      {

        tickets.map(ticket=>{

          const isApproved = approved[ticket.summary];

          const isRejected = rejected[ticket.summary];

          return(

            <div

              key={ticket.summary}

              className="approval-row"

              style={{

                opacity:

                  isApproved || isRejected

                  ? 0.5

                  : 1

              }}

            >

              <div className="approval-info">

                <div className="approval-task">

                  {ticket.summary}

                </div>

                <div className="approval-emp">

                  Recommended:

                  <span className="approval-strong">

                    {ticket.assignee || "Unassigned"}

                  </span>

                  &nbsp;·&nbsp;

                  {ticket.story_points} SP

                </div>

              </div>

              <div className="approval-actions">

                {

                  isApproved &&

                  <span className="badge-pill badge-green">

                    ✓ Approved

                  </span>

                }

                {

                  isRejected &&

                  <span className="badge-pill badge-red">

                    ✕ Rejected

                  </span>

                }

                {

                  !isApproved &&

                  !isRejected &&

                  <>

                    <button

                      className="btn btn-success btn-sm"

                      onClick={()=>doApprove(ticket)}

                    >

                      <CheckCircle2 size={14}/>

                      Approve

                    </button>

                    <button

                      className="btn btn-danger btn-sm"

                      onClick={()=>doReject(ticket)}

                    >

                      <XCircle size={14}/>

                      Reject

                    </button>

                  </>

                }

              </div>

            </div>

          );

        })

      }

    </div>

  );

}