from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Food Search</title>
    <style>
        body {
            font-family: Arial;
            background: #f2f2f2;
            text-align: center;
            padding-top: 80px;
        }
        .logo {
            font-size: 60px;
            font-weight: bold;
            margin-bottom: 20px;
        }
        input {
            width: 400px;
            padding: 12px;
            font-size: 18px;
            border-radius: 25px;
            border: 1px solid #ccc;
        }
        button {
            padding: 10px 20px;
            font-size: 16px;
            margin-left: 10px;
            background: #4285f4;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        .results {
            margin-top: 40px;
        }
        .meal {
            background: white;
            padding: 15px;
            margin: 15px auto;
            width: 60%;
            border-radius: 10px;
        }
        img {
            width: 200px;
            border-radius: 10px;
        }
    </style>
</head>
<body>

<div class="logo">FoodSearch</div>

<form method="get">
    <input type="text" name="q" placeholder="Search food..." required>
    <button type="submit">Search</button>
</form>

<div class="results">
    {% if meals %}
        {% for meal in meals %}
            <div class="meal">
                <h2>{{ meal['strMeal'] }}</h2>
                <img src="{{ meal['strMealThumb'] }}">
                <p><b>Category:</b> {{ meal['strCategory'] }}</p>
                <p><b>Area:</b> {{ meal['strArea'] }}</p>
            </div>
        {% endfor %}
    {% elif searched %}
        <p>No results found.</p>
    {% endif %}
</div>

</body>
</html>
"""


@app.route("/", methods=["GET"])
def home():
    query = request.args.get("q")
    meals = None
    searched = False

    if query:
        searched = True
        url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={query}"
        response = requests.get(url)
        data = response.json()
        meals = data.get("meals")

    return render_template_string(
        HTML,
        meals=meals,
        searched=searched
    )


if __name__ == "__main__":
    app.run(debug=True)
