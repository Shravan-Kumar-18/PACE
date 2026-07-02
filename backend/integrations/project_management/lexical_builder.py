"""
==========================================================
File : lexical_builder.py

Purpose:
Builds Plane Lexical JSON documents.

Converts TicketSchema into Plane's native
editor format.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""


class LexicalBuilder:

    # --------------------------------------------------
    # Text Node
    # --------------------------------------------------

    @staticmethod
    def text(value):

        return {

            "type": "text",

            "text": str(value)

        }

    # --------------------------------------------------
    # Heading
    # --------------------------------------------------

    @staticmethod
    def heading(text, level="h3"):

        return {

            "type": "heading",

            "tag": level,

            "children": [

                LexicalBuilder.text(text)

            ]

        }

    # --------------------------------------------------
    # Paragraph
    # --------------------------------------------------

    @staticmethod
    def paragraph(text):

        return {

            "type": "paragraph",

            "children": [

                LexicalBuilder.text(text)

            ]

        }

    # --------------------------------------------------
    # Bold Field
    # --------------------------------------------------

    @staticmethod
    def field(title, value):

        return {

            "type": "paragraph",

            "children": [

                {

                    "type": "text",

                    "text": f"{title}: ",

                    "format": 1

                },

                {

                    "type": "text",

                    "text": str(value)

                }

            ]

        }

    # --------------------------------------------------
    # Bullet List
    # --------------------------------------------------

    @staticmethod
    def bullet_list(items):

        return {

            "type": "list",

            "listType": "bullet",

            "children": [

                {

                    "type": "listitem",

                    "children": [

                        {

                            "type": "paragraph",

                            "children": [

                                LexicalBuilder.text(item)

                            ]

                        }

                    ]

                }

                for item in items

            ]

        }

    # --------------------------------------------------
    # Build Complete Document
    # --------------------------------------------------

    @staticmethod
    def build(ticket):

        return {

            "root": {

                "type": "root",

                "children": [

                    LexicalBuilder.heading(
                        f"📌 {ticket.summary}",
                        "h2"
                    ),

                    LexicalBuilder.field(
                        "👤 Assignee",
                        ticket.assignee
                    ),

                    LexicalBuilder.field(
                        "🔥 Priority",
                        ticket.priority.title()
                    ),

                    LexicalBuilder.field(
                        "📈 Story Points",
                        ticket.story_points
                    ),

                    LexicalBuilder.field(
                        "💼 Business Value",
                        ticket.business_value
                    ),

                    LexicalBuilder.heading(
                        "📝 Description"
                    ),

                    LexicalBuilder.paragraph(
                        ticket.description
                    ),

                    LexicalBuilder.heading(
                        "🏷 Labels"
                    ),

                    LexicalBuilder.bullet_list(
                        ticket.labels
                    ),

                    LexicalBuilder.heading(
                        "✅ Acceptance Criteria"
                    ),

                    LexicalBuilder.bullet_list(
                        ticket.acceptance_criteria
                    )

                ]

            }

        }