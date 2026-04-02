# Real-Time CDC Pipeline using Debezium and Kafka

## 📌 Overview
This project implements a real-time Change Data Capture (CDC) pipeline. It captures changes (INSERT, UPDATE, DELETE) from a PostgreSQL source database using Debezium and streams them through Kafka. A custom Python consumer processes these events and updates a target PostgreSQL database.

## 🏗️ Architecture

Source DB → Debezium → Kafka → Python Consumer → Target DB

## 📂 Project Structure

CDC_Pipeline_with_Debezium_Kafka/
│── docker-compose.yml
│── .env.example
│── consumer/
│     ├── Dockerfile
│     ├── requirements.txt
│     └── consumer.py
│── db-init/
│     ├── source-init.sql
│     └── target-init.sql
│── debezium/
│     ├── connector.json
│     └── register.sh
│── README.md


## ⚙️ Technologies Used

- Apache Kafka  
- Debezium  
- Kafka Connect  
- PostgreSQL  
- Python  
- Docker & Docker Compose  


## 🚀 Setup Instructions

### 1. Start the Project

docker-compose up -d

### 2. Check Running Services

docker-compose ps

### 3. Register Debezium Connector

curl -X POST -H "Content-Type: application/json" ^
--data @debezium/connector.json ^
http://localhost:8083/connectors

### 4. Verify Connector

curl http://localhost:8083/connectors/inventory-connector/status

## 🧪 Testing the Pipeline

### Insert Data into Source DB

docker exec -it cdc_pipeline_with_debezium_kafka-source-db-1 psql -U postgres


\c source_db;
INSERT INTO products (id, name, price_cents)
VALUES (1001, 'Test Product', 9999);


### Check Data in Target DB

docker exec -it cdc_pipeline_with_debezium_kafka-target-db-1 psql -U postgres


\c target_db;
SELECT * FROM products_replicated;


## 🔄 Supported Operations

* INSERT → replicated to target
* UPDATE → updated using UPSERT
* DELETE → removed from target


## 🔁 Data Transformation

* `price_cents` → `price_dollars`
* `created_at` → `source_created_at`

Example:
`9999 → 99.99`

## 🎯 Conclusion

This project demonstrates a real-time CDC pipeline using Debezium and Kafka with data transformation and reliable synchronization between databases.

## 👩‍💻 Author

Sunkara Sowmya