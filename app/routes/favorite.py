from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    session,
    url_for
)

from app.services.favorite_service import FavoriteService
from app.services.review_service import ReviewService
from app.services.restaurant_service import RestaurantService
from app.services.ai_service import AIService

favorite_bp = Blueprint(
    "favorite",
    __name__
)


@favorite_bp.route("/favorite/<int:restaurant_id>")
def add_favorite(restaurant_id):

    if "user_id" not in session:

        flash(
            "Please login first.",
            "warning"
        )

        return redirect(
            url_for("auth.login")
        )

    FavoriteService.add(
        session["user_id"],
        restaurant_id
    )

    flash(
        "Restaurant added to favorites.",
        "success"
    )

    return redirect(
        url_for(
            "restaurant.restaurant_detail",
            restaurant_id=restaurant_id
        )
    )


@favorite_bp.route("/favorite/remove/<int:restaurant_id>")
def remove_favorite(restaurant_id):

    if "user_id" not in session:

        flash(
            "Please login first.",
            "warning"
        )

        return redirect(
            url_for("auth.login")
        )

    FavoriteService.remove(
        session["user_id"],
        restaurant_id
    )

    flash(
        "Restaurant removed from favorites.",
        "info"
    )

    return redirect(
        url_for("favorite.favorites")
    )


@favorite_bp.route("/favorites")
def favorites():

    if "user_id" not in session:

        return redirect(
            url_for("auth.login")
        )

    restaurants = FavoriteService.get_restaurants_by_user(
        session["user_id"]
    )

    average_rating = 0

    if restaurants:

        average_rating = round(

            sum(r.rating for r in restaurants) /

            len(restaurants),

            2

        )

    ai_summary = (

        f"You currently saved {len(restaurants)} restaurants. "

        f"Average favorite rating is {average_rating}. "

        "SmartDiningAI will prioritize similar restaurants "

        "during future recommendations."

    )

    return render_template(

        "favorites.html",

        username=session["username"],

        restaurants=restaurants,

        favorite_count=len(restaurants),

        average_rating=average_rating,

        restaurant_count=RestaurantService.count(),

        review_count=ReviewService.count(),

        ai_summary=ai_summary

    )