from flask import Flask,render_template, request, url_for, session, redirect, flash

app = Flask(__name__)
app.secret_key = "1d0d869fef4e9396561a69ce898b0538"

products = [
        {"id": 1, "name": "Laptop", "price": 50000, "image": "laptop.png"},
        {"id": 2, "name": "Smartphone", "price": 20000, "image": "phone.png"},
        {"id": 3, "name": "Headphones", "price": 2000, "image": "headphones.png"}
    ]

@app.route('/')
def index():
        cart_count = len(session.get('cart',[]))
        return render_template('index.html',products=products,cart_count=cart_count)

@app.route('/add_cart/<int:product_id>')
def add_cart(product_id):
        if 'cart' not in session:
                session['cart'] = []

        product = next((p for p in products if p['id'] == product_id),None)
        if product:
                session['cart'].append({"id": product["id"], "name": product["name"], "price": product["price"], "image": product["image"]})
                session.modified = True
                
        return redirect(url_for('index'))

@app.route('/about')
def about():
        cart_count = len(session.get('cart',[]))
        return render_template("about.html",cart_count = cart_count)

@app.route('/contact')
def contact():
      cart_count = len(session.get('cart',[]))
      return render_template("contact.html",cart_count = cart_count)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if not product:
        return "Product not found", 404
    cart_count = len(session.get('cart', []))
    return render_template("product.html", product=product, cart_count=cart_count)

@app.route('/shop')
def shop():
      cart_count = len(session.get('cart',[]))
      return render_template('shop.html',products = products, cart_count = cart_count)

@app.route('/send-message', methods=['POST'])
def send_message():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')

    print(f"New message from {name} ({email}): {message}")

    flash("Thank you! Your message has been sent.", "success")
    return redirect('/contact')


@app.route('/cart')
def cart():
    carti = session.get('cart', [])
    total = sum(item['price'] for item in carti)
    return render_template('cart.html', cart_items=carti, total=total)

@app.route('/search')
def search():
    query = request.args.get('q', '').lower()
    if query:
        filtered = [p for p in products if query in p['name'].lower()]
    else:
        filtered = products

    cart_count = len(session.get('cart', []))  # show correct cart count
    return render_template('index.html', products=filtered, cart_count=cart_count)
       

if __name__ == "__main__":
        app.run(debug=True)