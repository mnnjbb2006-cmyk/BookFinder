from flask import Flask, render_template, request
import requests

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        book_name = request.form["book_name"]
        # Perform book search logic here
        try:
            header = {"User-Agent": "BookFinder (mnnjbb.2006@gmail.com)"}
            params = {"q": book_name, "limit": 50, "fields": [
                "title,author_name,first_publish_year,publisher"]}
            response = requests.get(
                "https://openlibrary.org/search.json", params=params, headers=header)
            response.raise_for_status()
            data = response.json()
            Books = data.get("docs", [])
            books = []
            for book in Books:
                books.append([book.get("title", "Unkown"), book.get("author_name", [])[0] if len(book.get("author_name", [])) > 0 else "Unkown", book.get(
                    "first_publish_year", "Unkown"), book.get("author_name", [])[0] if len(book.get("author_name", [])) > 0 else "Unkown"])
            return render_template("index.html", books=books)
        except Exception as e:
            print(f"Error: {e}")
    return render_template("index.html", books=[])


if __name__ == "__main__":
    app.run(debug=True)
