from flask import Flask, render_template, request, jsonify
import sqlite3
import os

app = Flask(__name__)
DB_NAME = "database.db"

def init_db():
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_msg TEXT NOT NULL,
                bot_msg TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()
        print("Database initialized successfully.")
    except Exception as e:
        print(f"Error initializing database: {e}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    try:
        user_input = request.json.get('message', '').strip()
        if not user_input:
            return jsonify({'response': 'Please enter a query.'})

        # Simple "AI" Logic
        response = ""
        user_input_lower = user_input.lower()

        if "headache" in user_input_lower:
            response = "It seems you might be dehydrated or stressed. Try drinking a glass of water and resting for a bit. If it persists, please consult a doctor."
        elif "fever" in user_input_lower:
             response = "You should monitor your temperature and stay hydrated. If it goes above 39°C (102°F), please see a doctor immediately."
        elif "cold" in user_input_lower:
            response = "Get plenty of rest and stay hydrated. Over-the-counter remedies might help with symptoms."
        else:
            response = "I am a simple demo AI. Your query seems complex. Please seek a medical professional for advice."

        # Store in Database
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO chats (user_msg, bot_msg) VALUES (?, ?)", (user_input, response))
            conn.commit()

        return jsonify({'response': response})

    except Exception as e:
        print(f"Error processing request: {e}")
        return jsonify({'response': 'An error occurred. Please try again.'}), 500

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
