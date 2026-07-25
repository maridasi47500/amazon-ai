from flask import Flask, render_template, request
from yourappdb import query_db, get_db
from flask import g

app = Flask(__name__)
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()
init_db()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route("/")
def hello_world():
    user = query_db('select * from contacts')
    the_username = "anonyme"
    one_user = query_db('select * from contacts where first_name = ?',
                [the_username], one=True)
    return render_template("hey.html", users=user, one_user=one_user, the_title="my title")
@app.route("/add_one_my_ai_training", methods=["GET","POST"])
def add_one_my_ai_training():

    if request.method == 'POST':

        the_username = "anonyme"
        one_user = query_db("insert into my_ai_training (title,content) values (:title,:content)",request.form)
        user = query_db('select * from my_ai_training')
        return render_template("my_ai_trainingform.html", my_ai_trainings=user, one_user=one_user, the_title="add new my_ai_training")
    user = query_db('select * from my_ai_training')
    one_user = query_db("select * from my_ai_training limit 1", one=True)
    return render_template("my_ai_trainingform.html", my_ai_trainings=user, one_user=one_user, the_title="add new my_ai_training")

@app.route("/add_one_my_physical_training", methods=["GET","POST"])
def add_one_my_physical_training():

    if request.method == 'POST':

        the_username = "anonyme"
        one_user = query_db("insert into my_physical_training (title,content) values (:title,:content)",request.form)
        user = query_db('select * from my_physical_training')
        return render_template("my_physical_trainingform.html", my_physical_trainings=user, one_user=one_user, the_title="add new my_physical_training")
    user = query_db('select * from my_physical_training')
    one_user = query_db("select * from my_physical_training limit 1", one=True)
    return render_template("my_physical_trainingform.html", my_physical_trainings=user, one_user=one_user, the_title="add new my_physical_training")

