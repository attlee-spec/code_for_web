from flask import Flask, render_template
import random

app = Flask(__name__)


@app.route('/donations')
def hello():
    message = 'Donations: £{0}'
    num = random.randint(0, 1000)  # Select a random number from 1 to 25.
    return message.format(num)


@app.route('/viewers')
def hello1():
    message = 'Viewer Counts: {0}'
    num = random.randint(0, 1000)  # Select a random number from 1 to 25.
    return message.format(num)


@app.route('/web')
def web():
    return render_template('newpage.html')


if __name__ == '__main__':
    app.run(debug=True)
