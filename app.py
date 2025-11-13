from flask import Flask

app = Flask(__name__)

@app.route('/halo-world')
def hello_world():
    return 'Hello, World!'

@app.route('/halo-dunia')
def hello_dunia():
    return 'Hello, Dunia!'

@app.route('/get')
def get():
    return 'Ini Get'

@app.route('/get-single')
def get_single():
    return 'Ini Get Single'

@app.route('/post')
def post():
    return 'Ini Post'

@app.route('/delete')
def delete():
    return 'Ini Delete'

@app.route('/put')
def put():
    return 'Ini Put'

if __name__ == '__main__':
    app.run(debug=True)