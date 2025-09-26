from flask import Flask, request, jsonify
import uuid

app = Flask(__name__)

# In-memory user storage
users = {}

# Helper function to validate user data
def validate_user_data(data):
    required_fields = ['name', 'email']
    if not all(field in data for field in required_fields):
        return False, "Missing required fields: name, email"
    if not isinstance(data['name'], str) or not isinstance(data['email'], str):
        return False, "Name and email must be strings"
    return True, ""

# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(list(users.values())), 200

# GET a single user by ID
@app.route('/users/<user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user), 200

# POST to create a new user
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    is_valid, message = validate_user_data(data)
    if not is_valid:
        return jsonify({"error": message}), 400
    
    user_id = str(uuid.uuid4())
    user = {
        "id": user_id,
        "name": data['name'],
        "email": data['email']
    }
    users[user_id] = user
    return jsonify(user), 201

# PUT to update an existing user
@app.route('/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    
    data = request.get_json()
    is_valid, message = validate_user_data(data)
    if not is_valid:
        return jsonify({"error": message}), 400
    
    users[user_id].update({
        "name": data['name'],
        "email": data['email']
    })
    return jsonify(users[user_id]), 200

# DELETE a user
@app.route('/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    
    deleted_user = users.pop(user_id)
    return jsonify({"message": "User deleted", "user": deleted_user}), 200

if __name__ == '__main__':
    app.run(debug=True)