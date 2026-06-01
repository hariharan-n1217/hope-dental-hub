from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Function to initialize the SQL Database
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    # Updated table structure to include the phone number column
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone INTEGER NOT NULL,
            date TEXT NOT NULL,
            service TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Run the database initialization
init_db()

# Route for the Home Page
@app.route('/')
def index():
    return render_template('index.html')

# Route to process form submissions
@app.route('/book', methods=['POST'])
def book_appointment():
    if request.method == 'POST':
        user_name = request.form['name']
        user_email = request.form['email']
        user_phone = request.form['phone']  # Comes in as a string from the form
        chosen_date = request.form['date']
        chosen_service = request.form['service']
        
        # STRICT BACKEND VALIDATION:
        # .isdigit() returns True ONLY if all characters are numbers (0-9).
        # This automatically rejects letters, symbols, and decimal points (floats).
        if not user_phone.isdigit():
            return "Error: Invalid Phone Number. Only whole numbers are allowed.", 400
        
        # Convert it safely to an integer now that it's verified
        phone_integer = int(user_phone)
        
        # Save data into the SQLite database
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO appointments (name, email, phone, date, service) 
            VALUES (?, ?, ?, ?, ?)
        ''', (user_name, user_email, phone_integer, chosen_date, chosen_service))
        
        conn.commit()
        conn.close()
        
        # Redirect to the success page
        return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)