from app.models.restaurant import Restaurant
from app.services.favorite_service import FavoriteService
from app.services.review_service import ReviewService
from app.services.ai_service import AIService


class RecommendationService:
    """
    SmartDiningAI Recommendation Engine

    Ranking Factors
    --------------------------
    • Restaurant Rating
    • Review Average
    • Review Count
    • Favorite Count
    • AI Analysis
    """

    @staticmethod
    def recommend(
            user_id=None,
            cuisine=None,
            min_rating=4.0,
            limit=20
    ):

        query = Restaurant.query

        if cuisine and cuisine != "All":
            query = query.filter(
                Restaurant.cuisine == cuisine
            )

        query = query.filter(
            Restaurant.rating >= min_rating
        )

        restaurants = query.all()

        recommendations = []

        for restaurant in restaurants:

            ai = AIService.analyze_restaurant(
                user_id,
                restaurant
            )

            recommendations.append({

                "restaurant": restaurant,

                "score": ai["score"],

                "confidence": ai["confidence"],

                "reason": ai["reason"],

                "tags": ai["tags"],

                "favorite_count":
                    FavoriteService.count_by_restaurant(
                        restaurant.id
                    ),

                "review_count":
                    ReviewService.count_by_restaurant(
                        restaurant.id
                    ),

                "average_review":
                    ReviewService.average_rating(
                        restaurant.id
                    )

            })

        recommendations.sort(

            key=lambda x: (

                x["score"],

                x["restaurant"].rating,

                x["favorite_count"],

                x["average_review"]

            ),

            reverse=True

        )

        return recommendations[:limit]

    @staticmethod
    def top_restaurants(limit=6):

        restaurants = (

            Restaurant.query

            .order_by(

                Restaurant.rating.desc(),

                Restaurant.name.asc()

            )

            .limit(limit)

            .all()

        )

        result = []

        for restaurant in restaurants:

            ai = AIService.analyze_restaurant(
                None,
                restaurant
            )

            result.append({

                "restaurant": restaurant,

                "score": ai["score"],

                "confidence": ai["confidence"],

                "reason": ai["reason"],

                "tags": ai["tags"],

                "favorite_count":
                    FavoriteService.count_by_restaurant(
                        restaurant.id
                    ),

                "review_count":
                    ReviewService.count_by_restaurant(
                        restaurant.id
                    ),

                "average_review":
                    ReviewService.average_rating(
                        restaurant.id
                    )

            })

        return result

    @staticmethod
    def search(keyword):

        if keyword is None:
            keyword = ""

        keyword = keyword.strip()

        if keyword == "":
            return RecommendationService.top_restaurants(
                50
            )

        pattern = f"%{keyword}%"

        restaurants = (

            Restaurant.query

            .filter(

                (Restaurant.name.ilike(pattern))

                |

                (Restaurant.cuisine.ilike(pattern))

            )

            .all()

        )

        result = []

        for restaurant in restaurants:

            ai = AIService.analyze_restaurant(
                None,
                restaurant
            )

            result.append({

                "restaurant": restaurant,

                "score": ai["score"],

                "confidence": ai["confidence"],

                "reason": ai["reason"],

                "tags": ai["tags"],

                "favorite_count":
                    FavoriteService.count_by_restaurant(
                        restaurant.id
                    ),

                "review_count":
                    ReviewService.count_by_restaurant(
                        restaurant.id
                    ),

                "average_review":
                    ReviewService.average_rating(
                        restaurant.id
                    )

            })

        result.sort(

            key=lambda x: x["score"],

            reverse=True

        )

        return result

    @staticmethod
    def dashboard_summary():

        return {

            "restaurants": Restaurant.query.count(),

            "favorites": FavoriteService.count(),

            "reviews": ReviewService.count()

        }