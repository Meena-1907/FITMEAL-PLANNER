from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Mock database
users = {}

# Home route to load HTML page
@app.route('/')
def home():
    return render_template('index.html')


# Signup route
@app.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()

    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    if email in users:
        return jsonify({"error": "User already exists"}), 400

    users[email] = {
        "name": name,
        "password": password
    }

    return jsonify({
        "message": "Signup successful",
        "user": name
    })


# Login route
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    email = data.get('email')
    password = data.get('password')

    user = users.get(email)

    if user and user['password'] == password:
        return jsonify({
            "message": "Login successful",
            "name": user['name']
        })

    return jsonify({"error": "Invalid credentials"}), 401


# Generate diet plan route
@app.route('/generate-plan', methods=['POST'])
def generate_plan():
    data = request.get_json()
    goal = data.get('goal', 'loss')

    plans = {
        "loss": [
            {
                "meal": "Breakfast",
                "item": "Oatmeal with Fruits",
                "img": "https://images.unsplash.com/photo-1517673400267-0251440c45dc?auto=format&fit=crop&w=400&q=80"
            },
            {
                "meal": "Lunch",
                "item": "Grilled Chicken Salad",
                "img": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=400&q=80"
            },
            {
                "meal": "Dinner",
                "item": "Vegetable Soup",
                "img": "https://images.unsplash.com/photo-1547592180-85f173990554?auto=format&fit=crop&w=400&q=80"
            }
        ],

        "gain": [
            {
                "meal": "Breakfast",
                "item": "Eggs and Toast",
                "img": "https://images.unsplash.com/photo-1525351484163-7529414344d8?auto=format&fit=crop&w=400&q=80"
            },
            {
                "meal": "Lunch",
                "item": "Rice and Chicken",
                "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?auto=format&fit=crop&w=400&q=80"
            },
            {
                "meal": "Dinner",
                "item": "Steak and Potatoes",
                "img": "https://images.unsplash.com/photo-1544025162-d76694265947?auto=format&fit=crop&w=400&q=80"
            }
        ],

        "maintain": [
            {
                "meal": "Breakfast",
                "item": "Greek Yogurt",
                "img": "https://images.unsplash.com/photo-1488477181946-6428a0291777?auto=format&fit=crop&w=400&q=80"
            },
            {
                "meal": "Lunch",
                "item": "Quinoa Bowl",
                "img": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=400&q=80"
            },
            {
                "meal": "Dinner",
                "item": "Turkey Stir Fry",
                "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?auto=format&fit=crop&w=400&q=80"
            }
        ]
    }

    selected_plan = plans.get(goal, plans['loss'])

    return jsonify({"plan": selected_plan})


if __name__ == '__main__':
    app.run(debug=True, port=5000)