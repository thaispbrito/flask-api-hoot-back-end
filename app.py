from flask import Flask, jsonify, request, g
from dotenv import load_dotenv
import psycopg2, psycopg2.extras
import jwt  
import os
import bcrypt
from auth_middleware import token_required
from auth_blueprint import authentication_blueprint
from hoots_blueprint import hoots_blueprint
from comments_blueprint import comments_blueprint

load_dotenv()

# Initialize Flask
# We'll use the pre-defined global '__name__' variable to tell Flask where it is.
app = Flask(__name__)

app.register_blueprint(authentication_blueprint)
app.register_blueprint(hoots_blueprint)
app.register_blueprint(comments_blueprint)

# Define our route
# This syntax is using a Python decorator, which is essentially a succinct way to wrap a function in another function.
@app.route('/')
def index():
  return "Hello, world!"

# Encoding JWT token with secret-based signature
@app.route('/sign-token', methods=['GET'])
def sign_token():
# Mock user object added
    user = {
        "id": 1,
        "username": "test",
        "password": "test"
    }
    token = jwt.encode(user, os.getenv('JWT_SECRET'), algorithm="HS256")
    # return token
    return jsonify({"token": token})


# Decoding token to verify JWT signature
@app.route('/verify-token', methods=['POST'])
def verify_token():
    try:
        token = request.headers.get('Authorization').split(' ')[1]
        decoded_token = jwt.decode(token, os.getenv('JWT_SECRET'), algorithms=["HS256"])
        return jsonify({"user": decoded_token})
    except Exception as err:
       return jsonify({"err": err.message})   

# # Fetching all users, if authenticated
# @app.route('/users')
# @token_required
# def users_index():
#     connection = get_db_connection()

#     cursor = connection.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
#     cursor.execute("SELECT id, username FROM users;")

#     users = cursor.fetchall()

#     connection.close()

#     return jsonify(users), 200
   

# # Fetching specific user by id, if authenticated
# @app.route('/users/<user_id>')
# @token_required
# def users_show(user_id):
#     # If the user is looking for the details of another user, block the request
#     # Send a 403 status code to indicate that the user is unauthorized
#     if int(user_id) != g.user["id"]:
#         return jsonify({"err": "Unauthorized"}), 403
    
#     connection = get_db_connection()
#     cursor = connection.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
#     cursor.execute("SELECT id, username FROM users WHERE id = %s;", (user_id))
#     user = cursor.fetchone()
#     connection.close()
#     if user is None:
#         return jsonify({"err": "User not found"}), 404
#     return jsonify(user), 200


# Running app in debug mode (for auto-refresh), by default on port 5000
app.run(debug=True, port=5001)


