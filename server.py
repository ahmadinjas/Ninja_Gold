

from flask import Flask, render_template, request, redirect, session
import random
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'keep it secret'

@app.route('/')
def index():
    if 'gold' not in session:
        session['gold'] = 0
        session['activities'] = []
    return render_template('index.html')

@app.route('/process_money', methods=['POST'])
def process_money():
    building = request.form['building']

    if building == 'farm':
        gold = random.randint(10, 20)
    elif building == 'cave':
        gold = random.randint(5, 10)
    elif building == 'house':
        gold = random.randint(2, 5)
    elif building == 'casino':
        gold = random.randint(-50, 50)

    session['gold'] += gold

    now = datetime.now().strftime("%Y/%m/ %d %I:%M %p")
    if gold >= 0:
        message = f"Earned {gold} golds from the {building}! ({now})"
        color = "green"
    else:
        message = f"Entered a casino and lost {abs(gold)} golds... Ouch.. ({now})"
        color = "red"


    activities = session['activities']
    activities.append({'message': message, 'color': color})
    session['activities'] = activities

    return redirect('/')

@app.route('/reset')
def reset():
    session.clear()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)