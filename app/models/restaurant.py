from app.extensions import db


class Restaurant(db.Model):
    __tablename__ = "restaurants"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    cuisine = db.Column(db.String(50), nullable=False)

    location = db.Column(db.String(150), nullable=False)

    rating = db.Column(db.Float, default=0)

    description = db.Column(db.Text)

    image_url = db.Column(db.String(255))

    reviews = db.relationship(
        "Review",
        backref="restaurant",
        lazy=True,
        cascade="all, delete-orphan"
    )

    favorites = db.relationship(
        "Favorite",
        backref="restaurant",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Restaurant {self.name}>"