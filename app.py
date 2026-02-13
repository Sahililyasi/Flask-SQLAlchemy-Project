from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///project.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(20))
    role = db.Column(db.String(20))
    email = db.Column(db.String(50))

@app.route('/')
def hello_world():
    return '<p>Hello, World!<p>'

@app.route('/add')
def add():
    admin = User(name = 'Aegon', role = 'Prince', email = 'aegon@gmail.com')
    db.session.add(admin)
    db.session.commit()
    return '<p> Data Added <p>'

@app.route('/show')
def show():
    users = User.query.all()
    for user in users:
        print(user.name, user.role, user.email)
    return '<p> Data Shown <p>'

@app.route('/update/<string:name>')
def update(name):
    user = User.query.filter_by(name=name).first()
    user.role = "Influencer"
    db.session.commit()
    return "User Updated"



@app.route('/delete/<string:name>')
def delete(name):
    user = User.query.filter_by(name=name).first()
    db.session.delete(user)
    db.session.commit()
    return "User Deleted"

@app.route('/show_all')
def show_all():
    users = User.query.all()
    
    return render_template('index.html', users=users)

@app.route("/show_f")
def show_f():
    users=User.query.filter(User.email.like("%gmail.com")).all()

    return render_template("index.html",users=users)

@app.route("/show_user")
def show_user():
    users=User.query.filter(User.name.like("A%")).all()

    return render_template("index.html",users=users)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)