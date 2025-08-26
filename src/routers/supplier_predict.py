from fastapi import APIRouter,status, HTTPException

import numpy as np
import joblib as jlb

from models.supplier_predict import SupplierInputData
from database.config import supplier_info_table, database

router = APIRouter()

model = jlb.load("ml_models/random_forest_model_tuned.joblib")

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
        "name": "Retail Sales Only suppliers",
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
        "name": "Retail Transfers Only suppliers",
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
        "name": "Retail Sales & Retail Transfers suppliers",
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
        "name": "Retail Sales & Warehouse Sales suppliers",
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
        "name": "Retail Transfers & Warehouse Sales suppliers",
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
        "name": "Warehouse Sales Only suppliers",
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

@router.get("/")
async def home():
    return {"message": "Hiii"}

@router.post("/predict", status_code=status.HTTP_200_OK)
async def predict_cluster(data: SupplierInputData):
    try: 
        input_array = np.array([[
        data.retail_sales,
        data.retail_transfers,
        data.warehouse_sales,
        data.recency
        ]])
        prediction = model.predict(input_array)
        output = prediction.tolist()[0]
        query = supplier_info_table.insert().values(  
        retail_sales=data.retail_sales,
        retail_transfers = data.retail_transfers,
        warehouse_sales = data.warehouse_sales,
        recency = data.recency,
        cluster = output)
        cluster_info = cluster_label.get(output, {"name": "Unknown", "actions": [], "characteristics": []})
        await database.execute(query)
        return {
            "cluster": output,
            "supplier_category": cluster_info["name"],
            "actions": cluster_info["actions"],
            "characteristics": cluster_info["characteristics"],
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=f"Invalid input data: {str(ve)}")