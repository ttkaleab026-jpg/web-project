from flask import Flask, render_template, redirect, url_for, flash, request
from flask_sqlalchemy import SQLAlchemy
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_urlsafe(64)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///kakak.db'
db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True)
    email = db.Column(db.String(80))


with app.app_context():
    db.create_all()


@app.route('/', methods=['POST', "GET"])
def home():
    users_data = User.query.all()
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        if not username or not email:
            flash("Form Must filled out", 'error')
            return redirect(url_for('home'))
        else:
            if "@" not in email:
                flash('Email Must Contain @ Symbol', 'error')
                return redirect(url_for('home'))
            else:
                exists_user = User.query.filter_by(username=username).first()
                if exists_user:
                    flash("Username Already Exists",'error')
                    return redirect(url_for('home'))
                else:
                    user_data = User(username=username, email=email)
                    db.session.add(user_data)
                    db.session.commit()
                    flash("Form Submitted Successfully", "success")
                    return redirect(url_for('home'))

    else:
        return render_template('100.html', users=users_data)


@app.route('/delete/<int:id>', methods=["POST"])
def delete(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    flash("Deleted Successfully", "error")
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True, port=3897489)