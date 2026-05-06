from models import db, User, Movie

class DataManager:
    def __init__(self, app=None):
        if app:
            self.init_app(app)

    def init_app(self, app):
        db.init_app(app)

    def get_users(self):
        return User.query.all()

    def get_user(self, user_id):
        return User.query.get(user_id)

    def get_user_movies(self, user_id):
        user = self.get_user(user_id)
        if user:
            return user.movies
        return []

    def create_user(self, name):
        new_user = User(name=name)
        db.session.add(new_user)
        db.session.commit()
        return new_user

    def add_movie(self, movie):
        db.session.add(movie)
        db.session.commit()

    def get_movie(self, movie_id):
        return Movie.query.get(movie_id)

    def update_movie(self, movie_id, title=None, year=None, director=None, poster_url=None):
        movie = self.get_movie(movie_id)
        if movie:
            if title: movie.title = title
            if year: movie.year = year
            if director: movie.director = director
            if poster_url: movie.poster_url = poster_url
            db.session.commit()
            return movie
        return None

    def delete_movie(self, movie_id):
        movie = self.get_movie(movie_id)
        if movie:
            db.session.delete(movie)
            db.session.commit()
            return True
        return False
