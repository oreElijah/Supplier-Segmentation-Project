from flask import Flask, render_template, request, jsonify, flash, session, redirect, url_for
import pandas as pd

from dotenv import load_dotenv
import os
import requests

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "random_shitt")

DATA_PATH = os.path.join("src", "data", "supplier_segmentation_v1.csv")
df = pd.read_csv(DATA_PATH)
cluster_counts = df['cluster'].value_counts().to_dict()
cluster_label = {
    0: {
        "name": "Strategic High-Value Suppliers",
        "actions": [
            "Negotiate long-term contracts to secure supply.",
            "Invest in relationship management to ensure loyalty.",
            "Conduct regular performance reviews to maintain quality."
        ],
        "characteristics": [
            "High retail sales, transfers, and warehouse activity.",
            "Low recency (frequent orders), indicating reliability.",
            "Critical to overall supply chain profitability."
        ]
    },
    1: {
        "name": "At-Risk Medium-Value Suppliers",
        "actions": [
            "Monitor performance closely for potential decline.",
            "Offer support or incentives to stabilize supply.",
            "Develop contingency plans for alternative suppliers."
        ],
        "characteristics": [
            "Moderate sales and transfers with increasing recency.",
            "Risk of becoming unreliable due to inconsistent orders.",
            "Requires attention to prevent loss of value."
        ]
    },
    2: {
        "name": "Emerging Low-Value Suppliers",
        "actions": [
            "Evaluate potential for growth and scalability.",
            "Provide training or resources to boost performance.",
            "Consider short-term partnerships to test reliability."
        ],
        "characteristics": [
            "Low but growing sales and transfer activity.",
            "Recent engagement suggests potential for development.",
            "Opportunity for cost-effective expansion."
        ]
    },
    3: {
        "name": "Spot-Buy Low-Value Suppliers",
        "actions": [
            "Use for one-off or emergency purchases only.",
            "Avoid long-term commitments due to low reliability.",
            "Compare pricing with other spot-buy options regularly."
        ],
        "characteristics": [
            "Low sales and transfers with high recency.",
            "Typically used for sporadic or urgent needs.",
            "Minimal strategic importance."
        ]
    },
    4: {
        "name": "Niche Low-Value Suppliers",
        "actions": [
            "Maintain as a backup for specific needs.",
            "Negotiate small, targeted contracts if beneficial.",
            "Assess periodically for relevance."
        ],
        "characteristics": [
            "Low sales and transfers in a specific category.",
            "High recency, indicating infrequent use.",
            "Serves a specialized but non-critical role."
        ]
    },
    -1: {
        "name": "Retail Sales Only Outliers",
        "actions": [
            "Investigate why warehouse and transfers are absent.",
            "Consider integrating into broader supply channels.",
            "Monitor for potential reclassification."
        ],
        "characteristics": [
            "Significant retail sales but no warehouse or transfer activity.",
            "Unusual pattern suggesting a retail-focused outlier.",
            "May indicate a niche retail strategy."
        ]
    },
    -2: {
        "name": "Retail Transfers Only Outliers",
        "actions": [
            "Analyze transfer efficiency and optimize routes.",
            "Explore adding retail sales or warehouse integration.",
            "Review for potential operational inefficiencies."
        ],
        "characteristics": [
            "Active retail transfers but no sales or warehouse data.",
            "Indicates a transfer-centric operation.",
            "Potential for untapped sales opportunities."
        ]
    },
    -3: {
        "name": "Retail Sales & Retail Transfers Outliers",
        "actions": [
            "Balance sales and transfer operations for efficiency.",
            "Assess warehouse integration to reduce costs.",
            "Conduct a supply chain audit."
        ],
        "characteristics": [
            "Active in retail sales and transfers but no warehouse.",
            "Unusual combination suggesting a hybrid model.",
            "Opportunity to streamline operations."
        ]
    },
    -4: {
        "name": "Retail Sales & Warehouse Sales Outliers",
        "actions": [
            "Optimize warehouse utilization for retail demand.",
            "Investigate missing transfer data.",
            "Enhance forecasting for better inventory management."
        ],
        "characteristics": [
            "Strong retail and warehouse sales but no transfers.",
            "Indicates a warehouse-focused retail supply chain.",
            "Potential gap in transfer logistics."
        ]
    },
    -5: {
        "name": "Retail Transfers & Warehouse Sales Outliers",
        "actions": [
            "Improve transfer-warehouse coordination.",
            "Explore retail sales opportunities.",
            "Audit logistics for cost savings."
        ],
        "characteristics": [
            "Active transfers and warehouse sales but no retail sales.",
            "Suggests a backend-focused supply chain.",
            "Opportunity to expand into retail."
        ]
    },
    -6: {
        "name": "Warehouse Sales Only Outliers",
        "actions": [
            "Investigate lack of retail or transfer activity.",
            "Consider repurposing for bulk storage or exports.",
            "Evaluate for potential reclassification."
        ],
        "characteristics": [
            "Significant warehouse sales but no retail or transfers.",
            "Indicates a warehouse-only operation.",
            "May serve a specialized bulk market."
        ]
    }
}

@app.route('/')
def dashboard():
    token = session.get("token")
    if not token:
        return redirect(url_for("login"))
    kpis = {
        "total_sales_growth": df["retail_sales"].mean() * 0.05,
        "cost_reduction": "-",
        "average_recency": df["recency"].mean()
    }
    return render_template('dashboard.html', kpis=kpis, cluster_counts=cluster_counts, df=df)

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        data = request.form
        response = requests.post('http://127.0.0.1:8000/predict/', json={
            "retail_sales": float(data['retail_sales']),
            "retail_transfers": float(data['retail_transfers']),
            "warehouse_sales": float(data['warehouse_sales']),
            "recency": float(data['recency'])
        })
        if response.status_code == 200:
            return render_template('predict.html', result=response.json())
        return jsonify({"error": "Prediction failed", "status": "error"}), response.status_code
    return render_template('predict.html')

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        data = request.form
        response = requests.post("http://127.0.0.1:8000/register", json={
            "email": str(data["email"]),
            "first_name":str(data["first_name"]),
            "last_name":str(data["last_name"]),
            "middle_name":data["middle_name"] or None,
            "password":str(data["password"])
        })
        res =response.json()
        confirm_url = res.get("confirmation_url")

        if response.status_code ==201:
            return render_template("login.html")
        return render_template("register.html", confirm_url=confirm_url)
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        data = request.form
        response = requests.post("http://127.0.0.1:8000/login", json={
            "email": str(data["email"]),
            "password": str(data["password"])
        })
        if response.status_code == 200:
            result=response.json()
            session["token"] = result["token"]
            flash(result["Message"], "success")
            return redirect(url_for("dashboard", result=result))  
        return render_template("login.html", error="Invalid credentials or unverified email")
    return render_template("login.html")

@app.route("/logout")
def logout():
    token = session.get("token")
    if token:
        response = requests.post("http://127.0.0.1:8000/logout", headers={
            "Authorization": f"Bearer {token}"
        })
        session.pop("token", None) 
        if response.status_code == 200:
            flash("Logged out successfully", "success")
            return redirect(url_for("login"))
    flash("You were not logged in", "warning")
    return redirect(url_for("login"))

if __name__ == '__main__':
    app.run(debug=True, port=5000)