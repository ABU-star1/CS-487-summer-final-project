from app.models.restaurant import Restaurant


class RestaurantService:

    @staticmethod
    def get_all():
        return (
            Restaurant.query
            .order_by(
                Restaurant.rating.desc(),
                Restaurant.name.asc()
            )
            .all()
        )

    @staticmethod
    def get_by_id(restaurant_id):
        return Restaurant.query.get_or_404(restaurant_id)

    @staticmethod
    def search(keyword=""):

        if keyword is None:
            keyword = ""

        keyword = keyword.strip()

        if keyword == "":
            return RestaurantService.get_all()

        keyword = f"%{keyword}%"

        return (
            Restaurant.query
            .filter(
                (Restaurant.name.ilike(keyword)) |
                (Restaurant.cuisine.ilike(keyword)) |
                (Restaurant.location.ilike(keyword))
            )
            .order_by(
                Restaurant.rating.desc(),
                Restaurant.name.asc()
            )
            .all()
        )

    @staticmethod
    def get_all_cuisines():

        cuisines = (
            Restaurant.query
            .with_entities(Restaurant.cuisine)
            .distinct()
            .all()
        )

        return sorted([
            cuisine[0]
            for cuisine in cuisines
            if cuisine[0]
        ])

    @staticmethod
    def top(limit=5):

        return (
            Restaurant.query
            .order_by(
                Restaurant.rating.desc(),
                Restaurant.name.asc()
            )
            .limit(limit)
            .all()
        )

    @staticmethod
    def count():
        return Restaurant.query.count()