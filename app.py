from flask import Flask

app = Flask(__name__)

@app.route('/')
def welcome():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Welcome to Flask</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            }
            .container {
                text-align: center;
                color: white;
            }
            h1 {
                font-size: 3em;
                margin-bottom: 0.5em;
            }
            p {
                font-size: 1.2em;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎉 Welcome to Flask!</h1>
            <p>Your app is running successfully on Azure App Service</p>
        </div>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True)
