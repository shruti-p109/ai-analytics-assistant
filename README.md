# AI Analytics Assistant

An AI-powered analytics assistant that converts natural language business questions into SQL queries and executes them against structured business data.

The application uses a local Large Language Model (Llama 3.1 via Ollama) to generate SQL, execute queries on an SQLite database, generate business insights, and visualize results through an interactive Streamlit interface.

## Features

* Natural Language to SQL (NL2SQL) query generation
* Conversational analytics interface
* Context-aware follow-up questions using session memory
* SQL execution against SQLite database
* Automated SQL repair and retry on query failures
* Business insight generation from query results
* Data visualization using charts
* Local LLM inference using Ollama and Llama 3.1

## Architecture

User Question
↓
Review Agent (Clarification Check)
↓
Query Agent (SQL Generation)
↓
SQLite Database
↓
Repair Agent (Query Correction & Retry)
↓
Insight Agent (Business Summary)
↓
Visualization & Response

## Project Structure

```text
app.py                # Streamlit application
load_data.py          # Loads Olist CSV data into SQLite
db_utils.py           # Database operations
query_agent.py        # SQL generation logic
review_agent.py       # Clarification handling
repair_agent.py       # SQL repair and retry logic
insight_agent.py      # Business insight generation
memory.py             # Conversation memory utilities
db.sqlite             # SQLite database (generated locally)

data/
├── olist_customers_dataset.csv
├── olist_orders_dataset.csv
├── olist_order_items_dataset.csv
└── olist_order_payments_dataset.csv
```

## Dataset

This project uses the Olist Brazilian E-Commerce Dataset available on Kaggle.

Tables currently used:

* Customers
* Orders
* Order Items
* Order Payments

## Tech Stack

* Python
* Streamlit
* Ollama
* Llama 3.1
* SQLite
* Pandas
* SQLAlchemy
* Matplotlib

## Setup Instructions

### 1. Clone Repository

```bash
git clone <repository-url>
cd sql-analyst-agent
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

Activate:

Windows

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Llama 3.1

```bash
ollama pull llama3.1:8b
```

### 5. Load Dataset

```bash
python load_data.py
```

This creates the local SQLite database.

### 6. Run Application

```bash
streamlit run app.py
```

## Example Questions

* Revenue by payment type
* Top 10 customers by number of orders
* Average payment value by payment type
* Top payment methods by revenue
* Revenue contribution by payment method

## Future Enhancements

* Improved conversational memory
* Advanced clarification workflows
* Additional Olist datasets
* Multi-step analytics workflows
* Dashboard export capabilities
* Cloud deployment

## Author

Personal AI Engineering Project focused on conversational analytics, NL2SQL generation, and LLM-powered business intelligence.
