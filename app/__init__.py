from flask import Flask, render_template

from config import Config

from app.extensions import db

from app.models import *

from app.routes.auth import auth_bp
from app.routes.dashboard import dashboard_bp
from app.routes.restaurant import restaurant_bp
from app.routes.recommendation import recommendation_bp
from app.routes.review import review_bp
from app.routes.profile import profile_bp


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(restaurant_bp)
    app.register_blueprint(recommendation_bp)
    app.register_blueprint(review_bp)
    app.register_blueprint(profile_bp)

    @app.route("/")
    def home():
        return render_template("index.html")

    with app.app_context():

        db.create_all()

        if Restaurant.query.count() == 0:

            restaurants = [

                Restaurant(
                    name="Lao Sze Chuan",
                    cuisine="Chinese",
                    location="Chinatown",
                    rating=4.8,
                    description="Authentic Sichuan cuisine."
                ),

                Restaurant(
                    name="MingHin Cuisine",
                    cuisine="Chinese",
                    location="South Loop",
                    rating=4.6,
                    description="Dim Sum and Cantonese food."
                ),

                Restaurant(
                    name="Duck Duck Goat",
                    cuisine="Chinese",
                    location="Fulton Market",
                    rating=4.5,
                    description="Modern Chinese restaurant."
                ),

                Restaurant(
                    name="Giordano's",
                    cuisine="Pizza",
                    location="Downtown",
                    rating=4.7,
                    description="Chicago deep dish pizza."
                ),

                Restaurant(
                    name="Lou Malnati's",
                    cuisine="Pizza",
                    location="River North",
                    rating=4.8,
                    description="Famous Chicago pizza."
                ),

                Restaurant(
                    name="Portillo's",
                    cuisine="American",
                    location="Downtown",
                    rating=4.6,
                    description="Chicago hot dogs and beef."
                ),

                Restaurant(
                    name="Girl & The Goat",
                    cuisine="American",
                    location="West Loop",
                    rating=4.8,
                    description="Award-winning American cuisine."
                ),

                Restaurant(
                    name="Sunda",
                    cuisine="Asian",
                    location="River North",
                    rating=4.5,
                    description="Modern Asian fusion."
                )

            ]

            db.session.add_all(restaurants)

            db.session.commit()

    return app