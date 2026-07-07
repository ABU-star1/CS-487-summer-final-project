from flask import (
    Blueprint,
    render_template,
    session,
    redirect,
    url_for
)

from app.services.review_service import ReviewService
from app.services.restaurant_service import RestaurantService
from app.services.favorite_service import FavoriteService

review_bp = Blueprint(
    "review",
    __name__
)


@review_bp.route("/review")
def review():

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )

    reviews = ReviewService.get_all()

    average_rating = 0

    if reviews:

        average_rating = round(

            sum(r.rating for r in reviews) / len(reviews),

            2

        )

    return render_template(

        "review.html",

        username=session["username"],

        reviews=reviews,

        review_count=len(reviews),

        average_rating=average_rating,

        restaurant_count=RestaurantService.count(),

        favorite_count=FavoriteService.count()

    )
