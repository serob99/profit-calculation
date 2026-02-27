
from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    
    if request.method == "POST":
        buy_price = float(request.form["buy_price"])
        sell_price = float(request.form["sell_price"])
        quantity = int(request.form["quantity"])
        profit = (sell_price - buy_price) * quantity
        result = f"<div class='result'>Ընդհանուր շահույթը: {profit} 💰</div>"

    return f"""
    <html>
    <head>
        <title>Profit Calculator</title>
        <style>
            body {{
                font-family: Arial;
                background: linear-gradient(to right, #667eea, #764ba2);
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }}
            .card {{
                background: white;
                padding: 40px;
                border-radius: 15px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
                text-align: center;
                width: 300px;
            }}
            input {{
                width: 100%;
                padding: 10px;
                margin: 8px 0;
                border-radius: 8px;
                border: 1px solid #ccc;
            }}
            button {{
                width: 100%;
                padding: 10px;
                border: none;
                border-radius: 8px;
                background: #667eea;
                color: white;
                font-size: 16px;
                cursor: pointer;
            }}
            button:hover {{
                background: #5563c1;
            }}
            .result {{
                margin-top: 20px;
                font-size: 18px;
                font-weight: bold;
                color: green;
            }}
        </style>
    </head>
    <body>
        <div class="card">
            <h2>Բիզնես Շահույթի Հաշվիչ 🚀</h2>
            <form method="post">
                <input type="text" name="buy_price" placeholder="Գնման գին">
                <input type="text" name="sell_price" placeholder="Վաճառքի գին">
                <input type="text" name="quantity" placeholder="Քանակ">
                <button type="submit">Հաշվել</button>
            </form>
            {result}
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
