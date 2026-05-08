from flask import Flask, render_template, request
from textblob import TextBlob
import math

app = Flask(__name__)

# Sample dataset (you can expand)
products = [
    
    {
        "id": 2,
        "name": "Women Summer Dress",
        "rating": 4.5,
        "image": "images/dress.jpg",
        "reviews": [
            "Beautiful dress and perfect fit",
            "Amazing quality",
            "Color faded after wash",
            "Loved it highly recommend",
            "Worth buying"
        ]
    },
    {
        "id": 3,
        "name": "Men Slim Fit Jeans",
        "rating": 4.0,
        "image": "images/jeans.jpg",
        "reviews": [
            "Perfect fitting jeans",
            "Fabric is okay not great",
            "Comfortable for daily wear",
            "Color faded after few washes",
            "Value for money"
        ]
    },
    {
        "id": 4,
        "name": "Women Kurti",
        "rating": 4.3,
        "image": "images/kurti.jpg",
        "reviews": [
            "Nice design and color",
            "Cloth quality is very good",
            "Size was slightly large",
            "Looks elegant",
            "Highly satisfied"
        ]
    },
    {
        "id": 5,
        "name": "Men Sports Shoes",
        "rating": 3.8,
        "image": "images/shoes.jpg",
        "reviews": [
            "Comfortable but not durable",
            "Good for running",
            "Sole came off after 1 month",
            "Lightweight and stylish",
            "Average quality"
        ]
    },
    {
        "id": 6,
        "name": "Women Handbag",
        "rating": 4.6,
        "image": "images/handbag.jpg",
        "reviews": [
            "Very classy and spacious",
            "Premium quality material",
            "Worth the price",
            "Loved the design",
            "Highly recommended"
        ]
    },
    {
        "id": 7,
        "name": "Men Formal Blazer",
        "rating": 4.1,
        "image": "images/blazer.jpg",
        "reviews": [
            "Perfect for office wear",
            "Looks professional",
            "Fit is slightly tight",
            "Material is good",
            "Satisfied with purchase"
        ]
    },
    {
        "id": 8,
        "name": "Women Ethnic Saree",
        "rating": 4.7,
        "image": "images/saree.jpg",
        "reviews": [
            "Beautiful saree and rich look",
            "Fabric is very soft",
            "Exactly as shown in image",
            "Perfect for occasions",
            "Excellent quality"
        ]
    },
    {
    "id": 8,
    "name": "Men Printed T-Shirt",
    "rating": 4.4,
    "image": "images/tshirt.jpg",
    "reviews": [
        "Soft fabric and comfortable",
        "Perfect fit and stylish design",
        "Color quality is good",
        "Worth buying",
        "Very trendy and lightweight"
    ]
},
    {
    "id": 9,
    "name": "Smart Wrist Watch",
    "rating": 4.5,
    "image": "images/watch.jpg",
    "reviews": [
        "Battery backup is excellent",
        "Stylish and modern look",
        "Very useful fitness features",
        "Display quality is amazing",
        "Good value for money"
    ]
},
    {
    "id": 10,
    "name": "Fashion Bracelet",
    "rating": 4.1,
    "image": "images/bracelet.jpg",
    "reviews": [
        "Elegant and stylish",
        "Looks premium",
        "Comfortable to wear",
        "Good finishing quality",
        "Perfect for daily use"
    ]
}
    
]

# Sentiment calculation
def analyze_sentiment(reviews):
    scores = []
    for review in reviews:
        polarity = TextBlob(review).sentiment.polarity
        scores.append(polarity)
    return sum(scores) / len(scores)

# Trust Score
def calculate_trust(rating, sentiment, review_count):
    return (0.4 * rating) + (0.3 * sentiment * 5) + (0.3 * math.log(review_count + 1))

# Purchase Intention
def purchase_intention(trust, rating):
    return (0.7 * trust) + (0.3 * rating)

@app.route('/')
def index():
    return render_template('index.html', products=products)

@app.route('/analyze/<int:product_id>')
def analyze(product_id):
    product = next(p for p in products if p["id"] == product_id)

    sentiment = analyze_sentiment(product["reviews"])
    trust = calculate_trust(product["rating"], sentiment, len(product["reviews"]))
    pi = purchase_intention(trust, product["rating"])

    # Classification
    if pi < 3:
        label = "Low"
    elif pi < 4:
        label = "Medium"
    else:
        label = "High"

    return render_template('result.html',
                           product=product,
                           sentiment=round(sentiment, 2),
                           trust=round(trust, 2),
                           pi=round(pi, 2),
                           label=label)

if __name__ == '__main__':
    app.run(debug=True)
