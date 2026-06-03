from app import db

class RentalHistory(db.Model):

    __tablename__ = "rental_history"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id")
    )

    house_name = db.Column(
        db.String(100)
    )

    start_date = db.Column(
        db.Date
    )

    end_date = db.Column(
        db.Date
    )

    rent = db.Column(
        db.Float
    )