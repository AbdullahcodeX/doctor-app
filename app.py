from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    # This is a professional "Hero" section template
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Dockerized Flask App</title>
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #f0f4f8;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }
            .container {
                background: white;
                padding: 3rem;
                border-radius: 15px;
                box-shadow: 0 10px 25px rgba(0,0,0,0.1);
                text-align: center;
                border-top: 8px solid #2496ed; /* Docker Blue */
            }
            h1 { color: #2496ed; margin-bottom: 10px; }
            p { color: #555; font-size: 1.2rem; }
            .badge {
                background: #e1f5fe;
                color: #0288d1;
                padding: 5px 15px;
                border-radius: 20px;
                font-weight: bold;
                font-size: 0.9rem;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🐳 Dockerized Python App</h1>
            <p>Your Flask application is running smoothly inside a container.</p>
            <div class="badge">Status: Active & Containerized</div>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    # Ensure it uses the port from environment variables or defaults to 6007
    port = int(os.getenv("APP_PORT", 6007))
    app.run(host="0.0.0.0", port=port)
