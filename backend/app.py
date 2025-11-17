from flask import Flask, request, abort, jsonify
from flask_cors import CORS
from database import init_db, get_db_connection

app = Flask(__name__)
CORS(app)
init_db()

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    try:
        search = request.args.get("search", "")
        conn = get_db_connection()

        if search:
            users = conn.execute("""
                SELECT * FROM users
                WHERE first_name LIKE ? OR last_name LIKE ?
                ORDER BY id
            """, (f"%{search}%", f"%{search}%")).fetchall()
        else:
            users = conn.execute("SELECT * FROM users ORDER BY id").fetchall()
        conn.close()

        users_list = []
        for user in users:
            users_list.append({
                "id": user["id"],
                "first_name": user["first_name"],
                "last_name": user["last_name"],
                "gender": user["gender"],
                "age": user["age"],
                "phone": user["phone"],
                "email": user["email"],
                "address": user["address"],
                "salary": user["salary"],
                "created_at": user["created_at"]
            })
        return jsonify(users_list), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500



# Информация про конкретного клиента
@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    try:
        #search = request.args.get("search", "")
        conn = get_db_connection()
        user = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        if user is None:
            return jsonify({"error": "Пользователь не найден"}), 404
        
        return jsonify({
            "id": user["id"],
            "first_name": user["first_name"],
            "last_name": user["last_name"],
            "gender": user["gender"],
            "age": user["age"],
            "phone": user["phone"],
            "email": user["email"],
            "address": user["address"],
            "salary": user["salary"],
            "created_at": user["created_at"]
        })

        # if search:
        #     users = conn.execute("""
        #         SELECT * FROM users
        #         WHERE first_name LIKE ? OR last_name LIKE ?
        #         ORDER BY id
        #     """, (f"%{search}%", f"%{search}%")).fetchall()
        # else:
        #     users = conn.execute("SELECT * FROM users ORDER BY id").fetchall()
        # conn.close()

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    

@app.route('/api/users', methods=['POST'])
def create_users():
    try:
        data = request.get_json()
        required_fields = ["first_name", "last_name", "gender", "age", "phone", "email", "address", "salary"]        
        for field in required_fields:
            if field not in data:
                return jsonify({"Ошибка": f"Пропущено обязательное поле: {field}"}), 400
            
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO users (first_name, last_name, gender, age, phone, email, address, salary)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["first_name"],
            data["last_name"],
            data["gender"],
            int(data["age"]),
            data["phone"],
            data["email"],
            data["address"],
            float(data["salary"]),
        ))
        user_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return jsonify({"id": user_id, "message": "Пользователь успешно создан"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/users', methods=['POST'])
def delete_user():
    try:
        data = request.get_json()
        user_to_delete: str
        found = False
        for user in data:
            if user == user_to_delete:
                found = True
                break
        
        if not found:
            return jsonify({"Ошибка": f"Пользователь {user_to_delete} не найден"}), 400
            
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE TABLE users (first_name, last_name, gender, age, phone, email, address, salary)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """)
        user_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return jsonify({"id": user_id, "message": "Пользователь успешно создан"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500