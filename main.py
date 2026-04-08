from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello, World! this is rommans server'

@app.route('/api/data')
def get_data():
    return {'message': 'This is API data'}

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)