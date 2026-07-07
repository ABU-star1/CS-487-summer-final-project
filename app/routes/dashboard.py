from flask import (
    Blueprint,
    render_template,
    redirect,
    session,
    url_for
)

from app.services.restaurant_service import RestaurantService
from app.services.review_service import ReviewService
from app.services.favorite_service import FavoriteService
from app.services.recommendation_service import RecommendationService
from app.services.ai_service import AIService

dashboard_bp = Blueprint(
    "dashboard",
    __name__
)


@dashboard_bp.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )

    recommendations = RecommendationService.top_restaurants(1)

    top_pick = None

    if recommendations:
        top_pick = recommendations[0]

    summary = AIService.generate_dashboard_summary(

        RestaurantService.count(),

        ReviewService.count(),

        FavoriteService.count()

    )

    return render_template(

        "dashboard.html",

        username=session["username"],

        restaurant_count=RestaurantService.count(),

        review_count=ReviewService.count(),

        favorite_count=FavoriteService.count_by_user(
            session["user_id"]
        ),

        total_favorites=FavoriteService.count(),

        top_restaurants=RestaurantService.top(5),

        latest_reviews=ReviewService.latest(5),

        ai_summary=summary,

        top_pick=top_pick

    )
