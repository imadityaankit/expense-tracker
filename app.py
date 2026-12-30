from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('expenses.db')
    conn.row_factory = sqlite3.Row
    return conn

# Table banana, sirf pehli baar chalega
conn = get_db()
conn.execute('''CREATE TABLE IF NOT EXISTS expenses 
                (id INTEGER PRIMARY KEY AUTOINCREMENT,
                 amount INTEGER,
                 category TEXT,
                 date TEXT)''')
conn.commit()
conn.close()

@app.route('/')
def home():
    conn = get_db()
    expenses = conn.execute('SELECT * FROM expenses').fetchall()
    total = sum(e['amount'] for e in expenses)
    conn.close()
    return render_template('index.html', expenses=expenses, total = total)

@app.route('/add', methods=['POST'])
def add():
    amount = request.form['amount']
    category = request.form['category']
    date = request.form['date']
    
    conn = get_db()
    conn.execute('INSERT INTO expenses (amount, category, date) VALUES (?, ?, ?)', 
                 (amount, category, date))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db()
    conn.execute('DELETE FROM expenses WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)