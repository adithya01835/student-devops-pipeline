
from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Aditya", "course": "Computer Science"},
    {"id": 2, "name": "Rahul", "course": "Information Science"},
    {"id": 3, "name": "Priya", "course": "Electronics"}
]

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Student Management System</title>
        <style>
            body {
                font-family: Arial;
                background: #f5f5f0;
                text-align: center;
                padding: 50px;
            }
            .container {
                background: white;
                padding: 30px;
                border-radius: 15px;
                max-width: 650px;
                margin: auto;
            }
            h1 { color: #28634d; }
            li {
                padding: 12px;
                margin: 8px;
                background: #e8f2e9;
                list-style: none;
                border-radius: 8px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Student Management System</h1>
            <p>End-to-End DevOps Mini Project</p>
            <h2>Registered Students</h2>
            <ul>
                <li>Aditya - Computer Science</li>
                <li>Rahul - Information Science</li>
                <li>Priya - Electronics</li>
            </ul>
            <p>Application Status: Running Successfully (v1.1 - Auto-Deployed via CI/CD)</p>
            <a href="/health">Check Application Health</a>
        </div>
    </body>
    </html>
    """

@app.route("/students")
def get_students():
    return jsonify(students)

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Student Management System"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
