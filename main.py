from flask import Flask, request, send_from_directory
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.get('/index')
def serve_index():
    return send_from_directory('.', 'index.html')

@app.get('/')
def hello_world():
    return 'Hello, world!'

@app.get('/get_data')
def get_data():
    data = {'name': 'vinner', 'age': 23}
    return data

@app.post('/post_data')
def post_data():
    data = request.get_json()
    print(data)
    return'data received'

@app.put('/put_data')
def put_data():
    data = request.get_json()
    print('Updated:', data)
    return 'data updated'

@app.delete('/delete_data')
def delete_data():
    print('Data deleted')
    return 'data deleted'

if __name__ == '__main__':
    app.run(debug = True)
    
    
    
