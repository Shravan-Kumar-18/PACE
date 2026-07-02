"""
File: recommendation_engine.py

Purpose:
Ranks employees for a task based on:

1. Skill Match
2. Performance
3. Experience
4. Current Workload

Always returns recommendations,
even if no exact skill match exists.
"""

from recommendation.skill_matcher import (
    find_matching_employees
)

from reasoning.reasoning_engine import (
    generate_reasoning
)


def recommend_employees(
        task,
        employees_df,
        workload_dict
):

    matched_employees = find_matching_employees(
        task,
        employees_df
    )

    # -----------------------------------
    # If no match exists,
    # consider everyone.
    # -----------------------------------

    use_all = False

    if len(matched_employees) == 0:

        use_all = True

        matched_employees = list(
            employees_df["Employee"]
        )

    recommendations = []

    for _, employee in employees_df.iterrows():

        employee_name = employee["Employee"]

        if employee_name not in matched_employees:
            continue

        performance_score = (
            employee["Performance"] * 10
        )

        experience_score = (
            employee["Experience_Years"] * 10
        )

        workload = workload_dict.get(
            employee_name,
            0
        )

        availability_score = (
            100 - workload
        )

        total_score = (

            performance_score

            + experience_score

            + availability_score

        )

        if use_all:

            confidence = min(

                round(
                    (total_score / 350) * 100
                ),

                60

            )

            skill_match = False

        else:

            confidence = min(

                round(
                    (total_score / 250) * 100
                ),

                100

            )

            skill_match = True

        employee_data = {

            "Skills":
            employee["Skills"],

            "Performance":
            employee["Performance"],

            "Experience":
            employee["Experience_Years"],

            "Workload":
            workload,

            "Skill_Match":
            skill_match

        }

        reasoning = generate_reasoning(
            employee_data
        )

        recommendations.append(

            {

                "Employee":
                employee_name,

                "Score":
                total_score,

                "Confidence":
                confidence,

                "Performance":
                employee["Performance"],

                "Experience":
                employee["Experience_Years"],

                "Workload":
                workload,

                "Skill_Match":
                skill_match,

                "Reasoning":
                reasoning

            }

        )

    recommendations.sort(

        key=lambda x: x["Score"],

        reverse=True

    )

    return recommendations