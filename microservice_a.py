from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)


@app.route("/highly-reviewed", methods=["GET"])
def get_highly_reviewed_music():

    conn = sqlite3.connect("music.db")
    cursor = conn.cursor()

    cursor.execute("SELECT title, artist, rating, reviews FROM music ORDER BY rating DESC")
    rows = cursor.fetchall()
    conn.close()

    # Convert query results to JSON format
    return jsonify([
        {"title": title, "artist": artist, "rating": rating, "reviews": reviews}
        for (title, artist, rating, reviews) in rows
    ])

@app.route("/update-highly-reviewed", methods=["POST"])
def update_highly_reviewed_music():
    data = request.json()
    title = data.get('title')
    artist = data.get('artist')
    rating = data.get('rating')

    conn = sqlite3.connect("music.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, rating, reviews FROM music WHERE title = ? and artist = ?", (title, artist))
    result = cursor.fetchone()
    musicID = result[0]
    totalRating = result[1] + rating
    totalReviews = result[2] + 1

    cursor.execute("UPDATE music SET rating = ?, reviews = ? WHERE id = ?", (totalRating, totalReviews, musicID))
    conn.commit()
    conn.close()
    
    return 


if __name__ == "__main__":
    app.run(debug=True, port=5001)
