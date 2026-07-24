from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Database connection function
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  # Update with your MySQL password
        database="money_manager"
    )

@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Fetch all transactions
    cursor.execute("SELECT * FROM transactions ORDER BY date DESC")
    transactions = cursor.fetchall()
    
    # Calculate current balance
    balance = sum(t['amount'] if t['type'] == 'income' else -t['amount'] for t in transactions)
    
    cursor.close()
    conn.close()
    
    return render_template('index.html', transactions=transactions, balance=balance)

@app.route('/add', methods=['POST'])
def add_transaction():
    t_type = request.form['type']
    category = request.form['category']
    amount = float(request.form['amount'])
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Insert new transaction
    cursor.execute(
        "INSERT INTO transactions (type, category, amount) VALUES (%s, %s, %s)", 
        (t_type, category, amount)
    )
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)