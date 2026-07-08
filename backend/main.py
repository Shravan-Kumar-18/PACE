"""
==========================================================
File : main.py

Purpose:
Entry point for the PACE Backend.

Responsibilities
----------------
• Create FastAPI application
• Configure Middleware
• Initialize Database
• Register Routers

Business logic DOES NOT belong here.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from contextlib import asynccontextmanager

from fastapi import FastAPI

from fastapi.middleware.cors import (
    CORSMiddleware
)

from database.database import Database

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

from routes.meeting_history_routes import (
    router as meeting_history_router
)

from routes.audit_routes import (
    router as audit_router
)

# --------------------------------------------------------
# Database Lifecycle
# --------------------------------------------------------

database = Database()


@asynccontextmanager
async def lifespan(app: FastAPI):

    print("\n===================================")
    print("Starting PACE Backend...")
    print("===================================\n")

    database.initialize()

    yield

    print("\n===================================")
    print("Stopping PACE Backend...")
    print("===================================\n")


# --------------------------------------------------------
# FastAPI App
# --------------------------------------------------------

app = FastAPI(

    title="PACE Backend",

    version="2.0.0",

    description="Project Automation & Coordination Engine",

    lifespan=lifespan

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

    prefix="/api",

    tags=["Health"]

)

app.include_router(

    meeting_router,

    prefix="/api",

    tags=["Meeting"]

)

app.include_router(

    approval_router,

    prefix="/api",

    tags=["Approval"]

)

app.include_router(

    ticket_router,

    prefix="/api",

    tags=["Tickets"]

)

app.include_router(

    provider_router,

    prefix="/api",

    tags=["Project Management"]

)

app.include_router(

    meeting_history_router,

    prefix="/api",

    tags=["Meeting History"]

)

app.include_router(

    audit_router,

    prefix="/api",

    tags=["Audit"]

)

# --------------------------------------------------------
# Root Endpoint
# --------------------------------------------------------

@app.get("/")

def home():

    """
    Root endpoint.
    """

    return {

        "application": "PACE",

        "status": "Running",

        "version": "2.0.0",

        "architecture": "LangGraph",

        "api": "/docs"

    }