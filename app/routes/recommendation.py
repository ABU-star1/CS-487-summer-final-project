from flask import (
    Blueprint,
    render_template,
    request,
    session
)

from app.services.recommendation_service import RecommendationService
from app.services.openai_service import OpenAIService

recommendation_bp = Blueprint(
    "recommendation",
    __name__
)


@recommendation_bp.route(
    "/recommendation",
    methods=["GET", "POST"]
)
def recommendation():

    user_id = session.get("user_id")

    cuisine = "All"

    min_rating = 4.0

    if request.method == "POST":

        cuisine = request.form.get(
            "cuisine",
            "All"
        )

        try:

            min_rating = float(

                request.form.get(
                    "min_rating",
                    4.0
                )

            )

        except ValueError:

            min_rating = 4.0

    recommendations = RecommendationService.recommend(

        user_id=user_id,

        cuisine=cuisine,

        min_rating=min_rating,

        limit=20

    )

    cuisines = [

        "All",

        "American",

        "Asian",

        "Chinese",

        "Italian",

        "Japanese",

        "Korean",

        "Mexican",

        "Pizza",

        "Thai",

        "Vietnamese"

    ]

    summary = RecommendationService.dashboard_summary()

    ai_summary = ""

    if recommendations:

        try:

            top = recommendations[0]["restaurant"]

            ai_summary = OpenAIService().generate_restaurant_reason(

                restaurant_name=top.name,

                cuisine=top.cuisine,

                rating=top.rating,

                description=top.description

            )

        except Exception as e:

            ai_summary = f"OpenAI Error: {e}"

    return render_template(

        "recommendation.html",

        recommendations=recommendations,

        cuisines=cuisines,

        selected_cuisine=cuisine,

        selected_rating=min_rating,

        total_restaurants=summary["restaurants"],

        total_reviews=summary["reviews"],

        total_favorites=summary["favorites"],

        ai_summary=ai_summary

    )