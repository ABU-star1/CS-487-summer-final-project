from flask import (
    Blueprint,
    render_template,
    request,
    session
)

from app.services.restaurant_service import RestaurantService
from app.services.review_service import ReviewService
from app.services.favorite_service import FavoriteService

restaurant_bp = Blueprint(
    "restaurant",
    __name__
)


@restaurant_bp.route(
    "/search",
    methods=["GET", "POST"]
)
def search():

    keyword = ""
    cuisine = ""

    restaurants = RestaurantService.get_all()
    cuisines = RestaurantService.get_all_cuisines()

    if request.method == "POST":

        keyword = request.form.get(
            "keyword",
            ""
        ).strip()

        cuisine = request.form.get(
            "cuisine",
            ""
        ).strip()

        restaurants = RestaurantService.search(
            keyword
        )

        if cuisine:

            restaurants = [

                restaurant

                for restaurant in restaurants

                if restaurant.cuisine == cuisine

            ]

    return render_template(

        "search.html",

        restaurants=restaurants,

        cuisines=cuisines,

        keyword=keyword,

        selected_cuisine=cuisine

    )


@restaurant_bp.route(
    "/restaurant/<int:restaurant_id>"
)
def restaurant_detail(restaurant_id):

    restaurant = RestaurantService.get_by_id(
        restaurant_id
    )

    reviews = ReviewService.get_by_restaurant(
        restaurant_id
    )

    average_rating = ReviewService.average_rating(
        restaurant_id
    )

    review_count = ReviewService.count_by_restaurant(
        restaurant_id
    )

    favorite_count = FavoriteService.count_by_restaurant(
        restaurant_id
    )

    is_favorite = False

    if "user_id" in session:

        is_favorite = FavoriteService.exists(

            session["user_id"],

            restaurant_id

        )

    return render_template(

        "restaurant.html",

        restaurant=restaurant,

        reviews=reviews,

        average_rating=average_rating,

        review_count=review_count,

        favorite_count=favorite_count,

        is_favorite=is_favorite

    )