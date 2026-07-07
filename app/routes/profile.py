from flask import (
    Blueprint,
    redirect,
    render_template,
    session,
    url_for
)

from app.services.favorite_service import FavoriteService
from app.services.review_service import ReviewService
from app.services.restaurant_service import RestaurantService
from app.services.ai_service import AIService

profile_bp = Blueprint(
    "profile",
    __name__
)


@profile_bp.route("/profile")
def profile():

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )

    user_id = session["user_id"]

    username = session["username"]

    favorite_restaurants = FavoriteService.get_restaurants_by_user(
        user_id
    )

    reviews = ReviewService.get_by_user(
        user_id
    )

    restaurant_count = RestaurantService.count()

    favorite_count = len(favorite_restaurants)

    review_count = len(reviews)

    if review_count == 0:
        average_rating = 0
    else:
        average_rating = round(
            sum(review.rating for review in reviews) / review_count,
            1
        )

    activity_score = min(
        100,
        favorite_count * 10 + review_count * 8
    )

    if activity_score >= 80:
        level = "Food Explorer"

    elif activity_score >= 60:
        level = "Restaurant Enthusiast"

    elif activity_score >= 30:
        level = "Active Member"

    else:
        level = "New Member"

    ai_summary = (
        f"{username} has saved {favorite_count} favorite restaurants, "
        f"written {review_count} reviews, "
        f"and maintains an average review score of {average_rating}. "
        f"Current activity level is '{level}'. "
        f"Continue exploring restaurants to improve recommendation accuracy."
    )

    return render_template(

        "profile.html",

        username=username,

        restaurant_count=restaurant_count,

        favorite_count=favorite_count,

        review_count=review_count,

        average_rating=average_rating,

        activity_score=activity_score,

        member_level=level,

        ai_summary=ai_summary,

        favorite_restaurants=favorite_restaurants,

        reviews=reviews

    )
