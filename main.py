from flask import Flask, render_template, redirect, url_for, flash, request

from models import db, Contact


app = Flask(__name__)
# app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///test.db"
app.config["SQLALCHEMY_DATABASE_URI"] = "..."
db.init_app(app)


# with app.app_context():
#     db.drop_all()
#     db.create_all()


@app.get("/")
def index():
    contacts = db.session.query(Contact).all()
    return render_template("index.html", contacts=contacts)


@app.post("/contact/")
def add_contact():
    contact = Contact(
        first_name=request.form.get("first_name"),
        last_name=request.form.get("last_name"),
        email=request.form.get("email"),
        city=request.form.get("city"),
        phone=request.form.get("phone"),
        address=request.form.get("address"),
    )
    db.session.add(contact)
    db.session.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
