# Customer Segmentation Data Prep (SQL + Pandas)

##  Project Overview

This project demonstrates an end-to-end **Customer Segmentation pipeline** using **SQL and Python (Pandas)**. The goal is to transform raw transactional data into meaningful customer segments using **RFM (Recency, Frequency, Monetary) analysis**.

The project simulates a real-world data workflow, including data ingestion, transformation, feature engineering, segmentation, and visualization.

---

##  Objectives

* Clean and process customer transaction data
* Aggregate data at customer level using SQL
* Perform RFM-based segmentation using Pandas
* Visualize customer behavior patterns
* Generate actionable business insights

---

##  Technologies Used

* Python
* Pandas
* PostgreSQL
* SQL
* Matplotlib
* Seaborn
* python-dotenv

---

##  Project Structure

```
customer-segmentation/
│── data/
│   ├── customers.csv
│   ├── customer_segments.csv
│
│── sql/
│   ├── schema.sql
│   ├── aggregation.sql
│
│── src/
│   ├── db_connection.py
│   ├── data_loader.py
│   ├── segmentation.py
│   ├── visualization.py
│
│── .env
│── .gitignore
│── requirements.txt
│── README.md
```

---

##  Project Workflow

### 1️⃣ Data Ingestion

* Load CSV data into PostgreSQL
* Create `transactions` table

### 2️⃣ Data Transformation (SQL)

* Aggregate data into `customer_summary`
* Calculate:

  * Frequency (number of orders)
  * Monetary (total spend)
  * Last purchase date

### 3️⃣ Feature Engineering (Pandas)

* Calculate **Recency**
* Generate **RFM scores**
* Combine into **RFM segments**

### 4️⃣ Customer Segmentation

Customers are categorized into:

* High Value
* Medium Value
* Low Value

### 5️⃣ Visualization

* Segment distribution
* Monetary analysis
* Frequency vs spending
* Recency trends

---

##  Sample Output

| customer_id | recency | frequency | monetary | segment      |
| ----------- | ------- | --------- | -------- | ------------ |
| 1           | 10      | 3         | 1500     | Medium Value |
| 2           | 25      | 1         | 500      | Low Value    |
| 3           | 5       | 4         | 7000     | High Value   |

---

##  Key Insights

* High-value customers contribute significantly to revenue
* Medium-value customers form the largest group
* Low-value customers show low engagement
* Higher frequency often correlates with higher spending
* Some customers show signs of inactivity (higher recency)

---

##  Environment Setup

Create a `.env` file:

```
DB_NAME=customer_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

---

##  How to Run

### 1. Activate virtual environment

```
venv\Scripts\activate
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run data pipeline

```
python -m src.data_loader
```

### 4. Run segmentation

```
python -m src.segmentation
```

### 5. Run visualization

```
python -m src.visualization
```






