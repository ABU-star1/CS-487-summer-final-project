from app.services.favorite_service import FavoriteService
from app.services.review_service import ReviewService


class AIService:
    """
    Explainable AI service.

    This service does not rely on external APIs.
    Instead, it generates transparent recommendation
    explanations based on user behavior and restaurant
    statistics.

    Future extension:
        Replace generate_reason() with an LLM call
        without changing other modules.
    """

    @staticmethod
    def analyze_restaurant(user_id, restaurant):
        """
        Generate a complete AI analysis for a restaurant.

        Returns:
            {
                "score": int,
                "confidence": str,
                "reason": str,
                "tags": list[str]
            }
        """

        score = AIService.calculate_score(
            user_id,
            restaurant
        )

        confidence = AIService.calculate_confidence(
            score
        )

        reason = AIService.generate_reason(
            user_id,
            restaurant
        )

        tags = AIService.generate_tags(
            restaurant
        )

        return {
            "score": score,
            "confidence": confidence,
            "reason": reason,
            "tags": tags
        }

    @staticmethod
    def calculate_score(user_id, restaurant):
        """
        AI recommendation score.

        Final score range:
            60 ~ 100
        """

        score = 60

        score += restaurant.rating * 6

        favorite_count = FavoriteService.count_by_restaurant(
            restaurant.id
        )

        review_count = ReviewService.count_by_restaurant(
            restaurant.id
        )

        average_review = ReviewService.average_rating(
            restaurant.id
        )

        score += min(favorite_count, 10)

        score += min(review_count, 10)

        score += average_review * 2

        if score > 100:
            score = 100

        return int(score)

    @staticmethod
    def calculate_confidence(score):
        """
        Convert score into confidence level.
        """

        if score >= 92:
            return "Very High"

        if score >= 84:
            return "High"

        if score >= 75:
            return "Medium"

        return "Low"

    @staticmethod
    def generate_reason(user_id, restaurant):
        """
        Produce an explainable recommendation.
        """

        reasons = []

        if restaurant.rating >= 4.8:
            reasons.append(
                "It is one of the highest-rated restaurants on the platform."
            )

        elif restaurant.rating >= 4.5:
            reasons.append(
                "It consistently receives excellent customer ratings."
            )

        favorite_count = FavoriteService.count_by_restaurant(
            restaurant.id
        )

        if favorite_count >= 5:
            reasons.append(
                "Many users have added this restaurant to their favorites."
            )

        review_count = ReviewService.count_by_restaurant(
            restaurant.id
        )

        if review_count >= 5:
            reasons.append(
                "The restaurant has a strong history of positive reviews."
            )

        average_review = ReviewService.average_rating(
            restaurant.id
        )

        if average_review >= 4.5:
            reasons.append(
                "Customers consistently give outstanding review scores."
            )

        if restaurant.cuisine:
            reasons.append(
                f"It is a highly recommended choice for {restaurant.cuisine} cuisine."
            )

        if not reasons:
            reasons.append(
                "This restaurant is recommended based on its overall quality and popularity."
            )

        return " ".join(reasons)

    @staticmethod
    def generate_tags(restaurant):
        """
        Generate feature tags displayed in the UI.
        """

        tags = []

        if restaurant.rating >= 4.8:
            tags.append("Top Rated")

        elif restaurant.rating >= 4.5:
            tags.append("Highly Rated")

        favorite_count = FavoriteService.count_by_restaurant(
            restaurant.id
        )

        if favorite_count >= 5:
            tags.append("Popular")

        review_count = ReviewService.count_by_restaurant(
            restaurant.id
        )

        if review_count >= 5:
            tags.append("Trending")

        if restaurant.cuisine:
            tags.append(restaurant.cuisine)

        if len(tags) == 0:
            tags.append("Recommended")

        return tags

    @staticmethod
    def generate_dashboard_summary(
        total_restaurants,
        total_reviews,
        total_favorites
    ):
        """
        Generate an AI summary for the dashboard.
        """

        return (
            f"SmartDiningAI analyzed {total_restaurants} restaurants, "
            f"{total_reviews} customer reviews and "
            f"{total_favorites} favorites. "
            "Recommendations are generated using restaurant ratings, "
            "review quality, popularity and dining preferences to help "
            "users discover restaurants that best match their interests."
        )