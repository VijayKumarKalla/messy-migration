from flask import request, jsonify
import sqlite3
import json
from app.utils import hash_password, validate_user_data
from app.db import get_db_connection

conn, cursor = get_db_connection()


def register_routes(app):

    @app.route('/')
    def home():
        return "User Management System"

    @app.route('/users', methods=['GET'])
    def get_all_users():
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()
        return jsonify(users)

    @app.route('/user/<user_id>', methods=['GET'])
    def get_user(user_id):
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        user = cursor.fetchone()
        if user:
            return jsonify(user)
        else:
            return jsonify({"error": "User not found"}), 404

    @app.route('/users', methods=['POST'])
    def create_user():
        try:
            data = request.get_json()
            name = data['name']
            email = data['email']
            password = data['password']

            valid, message = validate_user_data(name, email, password)
            if not valid:
                return jsonify({"error": message}), 400

            hashed_password = hash_password(password)
            cursor.execute(
                "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                (name, email, hashed_password)
            )
            conn.commit()
            return jsonify({"message": "User created successfully"}), 201

        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @app.route('/user/<user_id>', methods=['PUT'])
    def update_user(user_id):
        data = request.get_json()
        name = data.get('name')
        email = data.get('email')

        if name and email:
            cursor.execute(
                "UPDATE users SET name = ?, email = ? WHERE id = ?",
                (name, email, user_id)
            )
            conn.commit()
            return jsonify({"message": "User updated"})
        else:
            return jsonify({"error": "Invalid data"}), 400

    @app.route('/user/<user_id>', methods=['DELETE'])
    def delete_user(user_id):
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()
        return jsonify({"message": "User deleted"})

    @app.route('/search', methods=['GET'])
    def search_users():
        name = request.args.get('name')
        if not name:
            return jsonify({"error": "Please provide a name to search"}), 400

        query = "SELECT * FROM users WHERE name LIKE ?"
        cursor.execute(query, (f'%{name}%',))
        users = cursor.fetchall()
        return jsonify(users)

    @app.route('/login', methods=['POST'])
    def login():
        try:
            data = request.get_json()
            email = data['email']
            password = data['password']
            hashed_password = hash_password(password)

            cursor.execute(
                "SELECT * FROM users WHERE email = ? AND password = ?",
                (email, hashed_password)
            )
            user = cursor.fetchone()

            if user:
                return jsonify({"status": "success", "user_id": user[0]})
            else:
                return jsonify({"status": "failed"}), 401

        except Exception as e:
            return jsonify({"error": str(e)}), 400
