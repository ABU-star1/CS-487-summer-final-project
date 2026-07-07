from app.extensions import db
from app.models.favorite import Favorite
from app.models.restaurant import Restaurant


class FavoriteService:
    """
    Service layer for favorite-related business logic.
    """

    @staticmethod
    def get_all():
        """
        Return all favorite records.
        """
        return (
            Favorite.query
            .order_by(Favorite.id.desc())
            .all()
        )

    @staticmethod
    def get_by_user(user_id):
        """
        Return all favorites for a user.
        """
        return (
            Favorite.query
            .filter_by(user_id=user_id)
            .order_by(Favorite.id.desc())
            .all()
        )

    @staticmethod
    def get_restaurants_by_user(user_id):
        """
        Return restaurant objects favorited by a user.
        """
        return (
            Restaurant.query
            .join(Favorite, Favorite.restaurant_id == Restaurant.id)
            .filter(Favorite.user_id == user_id)
            .order_by(Restaurant.rating.desc(), Restaurant.name.asc())
            .all()
        )

    @staticmethod
    def exists(user_id, restaurant_id):
        """
        Check whether a restaurant is already in the user's favorites.
        """
        return (
            Favorite.query
            .filter_by(
                user_id=user_id,
                restaurant_id=restaurant_id
            )
            .first()
            is not None
        )

    @staticmethod
    def add(user_id, restaurant_id):
        """
        Add a restaurant to favorites.

        If it already exists, simply return the existing record.
        """
        favorite = (
            Favorite.query
            .filter_by(
                user_id=user_id,
                restaurant_id=restaurant_id
            )
            .first()
        )

        if favorite:
            return favorite

        favorite = Favorite(
            user_id=user_id,
            restaurant_id=restaurant_id
        )

        db.session.add(favorite)
        db.session.commit()

        return favorite

    @staticmethod
    def remove(user_id, restaurant_id):
        """
        Remove a restaurant from favorites.

        Returns:
            True if removed.
            False if no favorite existed.
        """
        favorite = (
            Favorite.query
            .filter_by(
                user_id=user_id,
                restaurant_id=restaurant_id
            )
            .first()
        )

        if favorite is None:
            return False

        db.session.delete(favorite)
        db.session.commit()

        return True

    @staticmethod
    def toggle(user_id, restaurant_id):
        """
        Toggle favorite status.

        Returns:
            True  -> Added to favorites.
            False -> Removed from favorites.
        """
        if FavoriteService.exists(user_id, restaurant_id):
            FavoriteService.remove(user_id, restaurant_id)
            return False

        FavoriteService.add(user_id, restaurant_id)
        return True

    @staticmethod
    def count():
        """
        Return total number of favorite records.
        """
        return Favorite.query.count()

    @staticmethod
    def count_by_user(user_id):
        """
        Return number of favorites for a user.
        """
        return (
            Favorite.query
            .filter_by(user_id=user_id)
            .count()
        )

    @staticmethod
    def count_by_restaurant(restaurant_id):
        """
        Return number of users who favorited a restaurant.
        """
        return (
            Favorite.query
            .filter_by(restaurant_id=restaurant_id)
            .count()
        )

    @staticmethod
    def top_restaurants(limit=5):
        """
        Return the restaurants with the highest number of favorites.

        Returns:
            List[(Restaurant, favorite_count)]
        """
        try:
            limit = int(limit)
        except (TypeError, ValueError):
            limit = 5

        if limit <= 0:
            limit = 5

        return (
            db.session.query(
                Restaurant,
                db.func.count(Favorite.id).label("favorite_count")
            )
            .join(
                Favorite,
                Favorite.restaurant_id == Restaurant.id
            )
            .group_by(Restaurant.id)
            .order_by(
                db.func.count(Favorite.id).desc(),
                Restaurant.rating.desc(),
                Restaurant.name.asc()
            )
            .limit(limit)
            .all()
        )