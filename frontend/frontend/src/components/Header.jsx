/*
File: Header.jsx

Purpose:
Displays the application banner for PACE.

Provides branding, platform description,
backend status and quick project information
similar to enterprise tools like Microsoft
Teams, Jira and Azure DevOps.
*/

// ----------------------------------
// Imports
// ----------------------------------

import {

    BrainCircuit,

    Wifi,

    CalendarDays,

    Building2

} from "lucide-react";

// ----------------------------------
// Component
// ----------------------------------

function Header() {

    const today = new Date();

    const date = today.toLocaleDateString(

        "en-IN",

        {

            day: "numeric",

            month: "long",

            year: "numeric"

        }

    );

    return (

        <div

            className="

                bg-gradient-to-r

                from-blue-700

                to-blue-500

                rounded-2xl

                shadow-lg

                p-8

                text-white

                mb-8

            "

        >

            <div

                className="

                    flex

                    justify-between

                    items-start

                    flex-wrap

                    gap-6

                "

            >

                {/* LEFT */}

                <div>

                    <div

                        className="

                            flex

                            items-center

                            gap-3

                        "

                    >

                        <BrainCircuit

                            size={42}

                        />

                        <div>

                            <h1

                                className="

                                    text-4xl

                                    font-bold

                                "

                            >

                                PACE

                            </h1>

                            <p

                                className="

                                    text-blue-100

                                "

                            >

                                Project Automation & Coordination Engine

                            </p>

                        </div>

                    </div>

                    <p

                        className="

                            mt-6

                            max-w-3xl

                            text-blue-50

                            leading-7

                        "

                    >

                        Transform meeting recordings into

                        AI-generated summaries,

                        project tasks,

                        employee recommendations

                        and approval-ready tickets —

                        all in one intelligent workspace.

                    </p>

                </div>

                {/* RIGHT */}

                <div

                    className="

                        bg-white/15

                        backdrop-blur-sm

                        rounded-xl

                        p-5

                        min-w-[260px]

                    "

                >

                    <div

                        className="

                            flex

                            items-center

                            gap-2

                            mb-3

                        "

                    >

                        <Wifi

                            size={18}

                        />

                        <span>

                            Backend Connected

                        </span>

                    </div>

                    <div

                        className="

                            flex

                            items-center

                            gap-2

                            mb-3

                        "

                    >

                        <Building2

                            size={18}

                        />

                        <span>

                            Prototype Version

                        </span>

                    </div>

                    <div

                        className="

                            flex

                            items-center

                            gap-2

                        "

                    >

                        <CalendarDays

                            size={18}

                        />

                        <span>

                            {date}

                        </span>

                    </div>

                </div>

            </div>

        </div>

    );

}

export default Header;