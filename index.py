from flask import Flask, render_template_string, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret"

# Simple product list
products = [
    {"id": 1, "name": "T-Shirt", "price": 20},
    {"id": 2, "name": "Shoes", "price": 50},
    {"id": 3, "name": "Hat", "price": 15}
]

@app.route("/")
def home():
    return render_template_string("""
    <h1>Simple Shop</h1>
    {% for p in products %}
        <p>{{ p.name }} - ${{ p.price }}</p>
        <a href="/add/{{ p.id }}">Add to Cart</a>
        <hr>
    {% endfor %}
    <a href="/cart">View Cart</a>
    """, products=products)

@app.route("/add/<int:id>")
def add_to_cart(id):
    cart = session.get("cart", [])
    cart.append(id)
    session["cart"] = cart
    return redirect(url_for("home"))

@app.route("/cart")
def cart():
    cart = session.get("cart", [])
    total = 0
    cart_items = []

    for item_id in cart:
        for p in products:
            if p["id"] == item_id:
                cart_items.append(p)
                total += p["price"]

    return render_template_string("""
    <h1>Your Cart</h1>
    {% for item in cart_items %}
        <p>{{ item.name }} - ${{ item.price }}</p>
    {% endfor %}
    <h3>Total: ${{ total }}</h3>
    <a href="/checkout">Che
