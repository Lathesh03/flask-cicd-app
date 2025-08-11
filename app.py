from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    # Change this line in app.py
    return 'Hello, World! This is our CI/CD Pipeline Target. v1.1'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
