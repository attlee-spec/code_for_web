from flask import Flask, render_template
import random

app = Flask(__name__)

@app.route('/')
def hello2():
    return render_template('index.html')


@app.route('/')
def home():
    return """
    <h1>Home Page</h1>
    <a href='/thanks'>Open Thank You Note</a>
    """

@app.route('/thanks')
def thanks():

    return render_template(
        "web.html",
        name="Bob",
        gift="football",
        verb="playing",
        noun="player",
        reason="practising after school",
        skill="shooting",
        team="Swindon United",
        goal="winning more matches",
        closing_word="Best wishes",
        author="Attlee"
    )


@app.route('/web')
def web():
    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)

