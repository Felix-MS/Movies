from flask import Flask, render_template, request, redirect, url_for
from data_manager import DataManager
from models import db, Movie
import os

app = Flask(__name__)

# Configure the SQLite database
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'instance', 'movies.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the database and data manager
db.init_app(app)
data_manager = DataManager()

# --- Routes ---

@app.route('/')
def index():
    users = data_manager.get_users()
    return render_template('index.html', users=users)

@app.route('/users', methods=['POST'])
def add_user_form():
    name = request.form.get('name')
    if name:
        data_manager.create_user(name)
    return redirect(url_for('index'))

@app.route('/users/<int:user_id>/movies', methods=['GET'])
def user_movies(user_id):
    user = data_manager.get_user(user_id)
    if not user:
        return render_template('404.html'), 404
    return render_template('user_movies.html', user=user)

@app.route('/users/<int:user_id>/add_movie', methods=['GET'])
def add_movie_get(user_id):
    user = data_manager.get_user(user_id)
    if not user:
        return render_template('404.html'), 404
    return render_template('add_movie.html', user=user)

@app.route('/users/<int:user_id>/add_movie', methods=['POST'])
def add_movie_post(user_id):
    user = data_manager.get_user(user_id)
    if not user:
        return render_template('404.html'), 404
    
    title = request.form.get('title')
    year = request.form.get('year')
    director = request.form.get('director')
    poster_url = request.form.get('poster_url')
    
    if title:
        new_movie = Movie(
            title=title,
            year=year,
            director=director,
            poster_url=poster_url,
            user_id=user_id
        )
        data_manager.add_movie(new_movie)
    
    return redirect(url_for('user_movies', user_id=user_id))

@app.route('/users/<int:user_id>/movies/<int:movie_id>/update', methods=['GET'])
def update_movie_get(user_id, movie_id):
    movie = data_manager.get_movie(movie_id)
    if not movie or movie.user_id != user_id:
        return render_template('404.html'), 404
    return render_template('update_movie.html', movie=movie)

@app.route('/users/<int:user_id>/movies/<int:movie_id>/update', methods=['POST'])
def update_movie_post(user_id, movie_id):
    title = request.form.get('title')
    year = request.form.get('year')
    director = request.form.get('director')
    poster_url = request.form.get('poster_url')
    
    data_manager.update_movie(movie_id, title, year, director, poster_url)
    return redirect(url_for('user_movies', user_id=user_id))

@app.route('/users/<int:user_id>/movies/<int:movie_id>/delete', methods=['POST'])
def delete_movie(user_id, movie_id):
    data_manager.delete_movie(movie_id)
    return redirect(url_for('user_movies', user_id=user_id))

# --- Error Handlers ---

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
