
from flask import Flask, render_template, request

app = Flask(__name__)

movies = [
    {
        "title": "Inception",
        "genre": "Sci-Fi",
        "rating": "8.8",
        "description": "A thief enters dreams to steal secrets."
    },
    {
        "title": "Interstellar",
        "genre": "Sci-Fi",
        "rating": "8.6",
        "description": "A team travels through space to save humanity."
    },
    {
        "title": "The Dark Knight",
        "genre": "Action",
        "rating": "9.0",
        "description": "Batman faces the Joker in Gotham City."
    },
    {
        "title": "Avengers: Endgame",
        "genre": "Action",
        "rating": "8.4",
        "description": "Heroes unite to defeat Thanos."
    }
]

@app.route("/")
def home():
    return render_template("index.html", movies=movies)

@app.route("/search", methods=["POST"])
def search():
    query = request.form.get("query", "").lower()
    filtered_movies = [
        movie for movie in movies
        if query in movie["title"].lower() or query in movie["genre"].lower()
    ]
    return render_template("index.html", movies=filtered_movies)

if __name__ == "__main__":
    app.run(debug=True)
