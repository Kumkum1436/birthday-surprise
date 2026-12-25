from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Birthday Surprise ❤️</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">

        <style>
            body {
                background: linear-gradient(135deg, #ff758c, #ff7eb3);
                font-family: Arial;
                text-align: center;
                color: white;
                padding: 30px 15px;
            }

            .container {
                background: rgba(255,255,255,0.2);
                padding: 25px;
                border-radius: 25px;
                max-width: 400px;
                margin: auto;
            }

            img {
                width: 85%;
                border-radius: 20px;
                margin-top: 20px;
                box-shadow: 0 5px 20px #9e315d;
            }

            button {
                background: white;
                color: #ff4081;
                border: none;
                padding: 14px 25px;
                border-radius: 30px;
                font-size: 17px;
                margin: 15px;
                cursor: pointer;
            }

            #surprise {
                display: none;
            }

            h1 {
                font-size: 30px;
            }

            .heart {
                font-size: 30px;
                animation: beat 1s infinite;
            }

            @keyframes beat {
                50% { transform: scale(1.3); }
            }
        </style>
    </head>

    <body>

        <div class="container">

            <h1>🎂 Happy Birthday! 🎂</h1>

            <p>Someone has a special surprise for you ❤️</p>

            <button onclick="openGift()">
                Open Your Surprise 🎁
            </button>

            <div id="surprise">

                <h2>Surprise!!! 🥳❤️</h2>

                <img src="/static/photo.jpg">

                <h2>Wishing You A Very Happy Birthday! 💖</h2>

                <p>
                May your life be filled with happiness,
                love, success and beautiful memories.
                </p>

                <div class="heart">❤️ 💕 ❤️</div>

                <button onclick="showGift()">
                    Open Your Gift 🎁
                </button>

                <h2 id="gift"></h2>

            </div>

        </div>

        <script>
            function openGift() {
                document.getElementById("surprise").style.display = "block";
            }

            function showGift() {
                document.getElementById("gift").innerHTML =
                "🎉 Your Special Gift is Love, Happiness & Unlimited Smiles! ❤️🎁";
            }
        </script>

    </body>
    </html>
    """

    return render_template_string(html)


if __name__ == "__main__":
    app.run(debug=True)




    
