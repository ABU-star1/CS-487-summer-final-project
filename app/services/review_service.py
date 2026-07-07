from sqlalchemy import func

from app.extensions import db
from app.models.review import Review


class ReviewService:
    """
    Service layer for review-related business logic.
    """

    @staticmethod
    def get_all():
        """
        Return all reviews ordered by newest first.
        """
        return (
            Review.query
            .order_by(Review.created_at.desc())
            .all()
        )

    @staticmethod
    def get_by_id(review_id):
        """
        Return a review or raise 404.
        """
        return Review.query.get_or_404(review_id)

    @staticmethod
    def get_by_restaurant(restaurant_id):
        """
        Return all reviews for a restaurant.
        """
        return (
            Review.query
            .filter_by(restaurant_id=restaurant_id)
            .order_by(Review.created_at.desc())
            .all()
        )

    @staticmethod
    def get_by_user(user_id):
        """
        Return all reviews written by a user.
        """
        return (
            Review.query
            .filter_by(user_id=user_id)
            .order_by(Review.created_at.desc())
            .all()
        )

    @staticmethod
    def create(user_id, restaurant_id, rating, comment):
        """
        Create a new review.
        """
        review = Review(
            user_id=user_id,
            restaurant_id=restaurant_id,
            rating=int(rating),
            comment=(comment or "").strip()
        )

        db.session.add(review)
        db.session.commit()

        return review

    @staticmethod
    def update(review_id, rating, comment):
        """
        Update an existing review.
        """
        review = Review.query.get_or_404(review_id)

        review.rating = int(rating)
        review.comment = (comment or "").strip()

        db.session.commit()

        return review

    @staticmethod
    def delete(review_id):
        """
        Delete a review.
        """
        review = Review.query.get_or_404(review_id)

        db.session.delete(review)
        db.session.commit()

    @staticmethod
    def count():
        """
        Return total number of reviews.
        """
        return Review.query.count()

    @staticmethod
    def count_by_restaurant(restaurant_id):
        """
        Return the number of reviews for a restaurant.
        """
        return (
            Review.query
            .filter_by(restaurant_id=restaurant_id)
            .count()
        )

    @staticmethod
    def average_rating(restaurant_id):
        """
        Return the average rating for a restaurant.

        Returns:
            float
        """
        value = (
            db.session.query(func.avg(Review.rating))
            .filter(Review.restaurant_id == restaurant_id)
            .scalar()
        )

        if value is None:
            return 0.0

        return round(float(value), 2)

    @staticmethod
    def latest(limit=5):
        """
        Return the latest reviews.
        """
        try:
            limit = int(limit)
        except (TypeError, ValueError):
            limit = 5

        if limit <= 0:
            limit = 5

        return (
            Review.query
            .order_by(Review.created_at.desc())
            .limit(limit)
            .all()
        )