# SupplierSegmentationProject

A data-driven project for supplier segmentation using Python, Flask,
FastAPI, and machine learning, designed to analyze and categorize
suppliers based on sales, transfers, and recency data.

## Features

-   **Supplier Clustering**: Utilizes K-means clustering to analyze
    supplier data, followed by a machine learning model trained on the
    processed results to segment suppliers (e.g., Strategic High-Value
    Suppliers, At-Risk Medium-Value Suppliers).
-   **Interactive Dashboard**: Displays Key Performance Indicators
    (KPIs) like Total Sales Growth, Cost Reduction, and Average Recency,
    with pie and bar charts for cluster and recency distribution.
-   **Prediction Endpoint**: Allows real-time prediction of supplier
    clusters via a FastAPI API, including recommended actions and
    characteristics, secured with authentication.
-   **User-Friendly Interface**: Separate Flask-based pages for
    dashboard and prediction, with a modern, responsive design.

## Technologies

-   **Python**: Core programming language used.
-   **Flask**: Web framework for the login, register, dashboard and predict pages.
-   **FastAPI**: API framework for prediction and authentication endpoints.
-   **K-means**: Clustering algorithm for initial data analysis.
-   **Machine Learning Model**: Random Forest model Trained on processed K-means results for
    final segmentation.
-   **Chart.js**: JavaScript library for data visualization.
-   **SQLAlchemy**: For PostgreSQL database integration.

## Prerequisites

-   Python 3.8+
-   Git (for version control)
-   pip (for installing dependencies)
-   PostgreSQL (for database)

## Installation

1.  Clone the repository:

    ``` bash
    git clone https://github.com/yourusername/SupplierSegmentationProject.git
    cd SupplierSegmentationProject
    ```

2.  Create a virtual environment and activate it:

    ``` bash
    python -m venv venv
    venv\Scripts\activate  # On Windows
    ```

3.  Install dependencies:

    ``` bash
    pip install flask fastapi uvicorn sqlalchemy psycopg2-binary pandas requests python-decouple
    ```

4.  Set up the database:

    -   Install PostgreSQL and create a database (e.g., supplier_db).

    -   Create a `.env` file in the project root with:

        ``` text
        DATABASE_URL=postgresql://username:password@host:port/supplier_db
        ```

    -   Update `src/database/config.py` to use the `DATABASE_URL`.

5.  Ensure your data file (`supplier_segmentation.csv`) is in the
    `src/data/` directory.

## Usage

1.  Start the FastAPI server:

    ``` bash
    cd src
    uvicorn main:app --host 0.0.0.0 --port 8000 --reload
    ```

2.  Start the Flask application:

    ``` bash
    cd ..
    python app_web.py
    ```

3.  Open your browser and visit:

    -   Dashboard: http://127.0.0.1:5000/ (requires authentication)
    -   Predict Page: http://127.0.0.1:5000/predict (requires
        authentication)
