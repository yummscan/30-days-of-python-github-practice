from analyser import word_count
from analyser import character_count
from analyser import word_tally
from flask import Flask, request
app = Flask(__name__)

@app.route('/')
def home ():
    return 'Hello!'

@app.route('/about')
def about():
    return '<h1>First day learning flask</h1>'

@app.route('/count')
def count():
    sentence = 'the cat the dog'
    return f'Word count is: {word_count(sentence)}<br>Character count is: {character_count(sentence)}<br>Most common word is: {word_tally(sentence)}'

@app.route('/analyse', methods=['GET', 'POST'])
def analyser():
    if request.method == 'POST':
        sentence = request.form["sentence"]
        return f'Word count is: {word_count(sentence)}<br>Character count is: {character_count(sentence)}<br>Most common word is: {word_tally(sentence)}'
    return '''
    <form method="POST">
        <input name="sentence">
        <button>analyse</button>
    </form>
    '''

if __name__ == '__main__':
    app.run(debug=True, port=5001)