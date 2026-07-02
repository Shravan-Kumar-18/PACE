"""
==========================================================
File : main.py

Purpose:
Entry point for the PACE Backend.

Responsibilities
----------------
• Create FastAPI application
• Configure CORS
• Register routers

Business logic DOES NOT belong here.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from fastapi import FastAPI

from fastapi.middleware.cors import (
    CORSMiddleware
)

# --------------------------------------------------------
# Route Imports
# --------------------------------------------------------

from routes.meeting_routes import (
    router as meeting_router
)

from routes.approval_routes import (
    router as approval_router
)

from routes.ticket_routes import (
    router as ticket_router
)

from routes.provider_routes import (
    router as provider_router
)

from routes.health_routes import (
    router as health_router
)

# --------------------------------------------------------
# FastAPI App
# --------------------------------------------------------

app = FastAPI(

    title="PACE Backend",

    version="2.0",

    description="Project Automation & Coordination Engine"

)

# --------------------------------------------------------
# CORS
# --------------------------------------------------------

app.add_middleware(

    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)

# --------------------------------------------------------
# Register Routers
# --------------------------------------------------------

app.include_router(

    health_router,

    tags=["Health"]

)

app.include_router(

    meeting_router,

    tags=["Meeting"]

)

app.include_router(

    approval_router,

    tags=["Approval"]

)

app.include_router(

    ticket_router,

    tags=["Tickets"]

)

app.include_router(

    provider_router,

    tags=["Project Management"]

)

# --------------------------------------------------------
# Root Endpoint
# --------------------------------------------------------

@app.get("/")
def home():

    """
    Health endpoint.

    Used by frontend
    to verify backend connectivity.
    """

    return {

        "Application": "PACE",

        "Status": "Running",

        "Version": "2.0"

    }