import sqlite3

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    db = sqlite3.connect('movies.db')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM movies')
    #tutaj musze dokonczyć usuwanie z bazy! + zmodyfikować HTML home
    if request.method == 'POST':
        movies_to_remove_ids = request.form.getlist('movieToRemove')
        movies_to_remove_ids = [int(mid) for mid in movies_to_remove_ids]
        for mid in movies_to_remove_ids:
            cursor.execute('DELETE FROM movies WHERE id = ?', (mid,))
        db.commit()
    cursor.execute('SELECT * FROM movies')
    movies = cursor.fetchall()
    db.close()

    return render_template('home.html', movies = movies)
@app.route('/addMovie', methods=['GET', 'POST'])
def add_movie(title=None, year=None, actors=None):
    if request.method == 'POST':
        db = sqlite3.connect('movies.db')
        cursor = db.cursor()
        title = request.form.get('title')
        year = request.form.get('year')
        actors = request.form.get('actors')
        #dodać do bazy rekord
        cursor.execute(f'INSERT INTO movies (title, year, actors) VALUES ("{title}","{year}","{actors}")')
        db.commit()
        return redirect(url_for('home'))
    return render_template('add.html')




if __name__ == '__main__':
    app.run()