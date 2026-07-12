Airflow Case Study - Orchestrate Batch + Streaming Pipelines
    You will build a small real-world data engineering workflow:
        Apache Airflow
        Batch processing
        Streaming simulation
        DAG orchestration

What you will build:
    We will create a pipeline :
        Generate Sales Data

        Batch Processing

        Streaming Processing

        Final Report


    Suppose company receives:
        Batch Data  - Daily csv sales file
        Streaming data  - live transactions
        Airflow orcehstrate both workflows

    What you will learn ?
        Create multiple Airflow tasks
        Simulate batch processing
        Simulate streaming pipeline
        orcehstrate workflow dependencies
        Run complete pipeline

    Project Structure

            C:\AirflowDocker
            │
            ├── dags
            │   └── batch_stream_pipeline.py
            │
            ├── data
            │   ├── sales.csv
            │   └── processed_sales.csv


    Open VSCode
        Open project folder : C:\AirflowDocker

    Note: Docker Desktop Running

    Start Airflow
        Terminal -> New Terminal

        > docker compose up

        wait for few minutes...
    
    Open Airflow UI
        visit:
            http://localhost:8081

        Login:
            airflow airflow


Part 2 - Create Data Folder
    Step 4 - Create Folder "data" inside 
        C:\AirflowDocker\data

    Final Structure
        C:\AirflowDocker
        │
        ├── dags
        ├── data
        └── docker-compose.yaml                        

Part 3 - Create DAG File
    Step 5 - Create Python File
        Inside: C:\AirflowDocker\dags
        Create file: batch_stream_pipeline.py

    Step 6 - DAG file
        from airflow import DAG
        from airflow.operators.python import PythonOperator
        from datetime import datetime
        import pandas as pd
        import random
        import time
        import os

        DATA_PATH = "/opt/airflow/data"

        def generate_sales_data():
            sales = []

            for i in range(1,11):
                sales.append({
                    "order_id":i,
                    "amount": random.randint(100,1000)
                })

            df = pd.DataFrame(sales)

            os.makedirs(DATA_PATH, exist_ok=True)

            df.to_csv(f"{DATA_PATH}/sales.csv",index=False)

            print("Sales data generated")

        def batch_processing():
            df = pd.read_csv(f"{DATA_PATH}/sales.csv")
            df["tax"] = df["amount"] * 0.18

            df["final_amount"] = df["amount"] + df["tax"]

            df.to_csv(f"{DATA_PATH}/processed_sales.csv",index=False)
            print("Batch Processing Completed")

        def streaming_processing():
            df = pd.read_csv(f"{DATA_PATH}/processed_sales.csv")

            for index, row in df.iterrows():
                print(
                    f"Streaming Order: "
                    f"{row['order_id']} "
                    f"Amount: {row['final_amount']}"
                )

                time.sleep(1)
            
            print("Streaming Completed")
        
        def generate_report():
            df = pd.read_csv(f"{DATA_PATH}/processed_sales.csv")
            total_sales = df["final_amount"].sum()
            print(f"Total Sales: {total_sales}")

        
        with DAG(
            dag_id="batch_stream_pipeline",
            start_date=datetime(2026,1,1),
            schedule="@daily",
            catcup=False,
            tags=["case-study"]
        ) as dag:
            task1 = PythonOperator(
                task_id="generate_sales_data",
                python_callable=generate_sales_data
            )

            task2 = PythonOperator(
                task_id="batch_processing",
                python_callable=batch_processing
            )

            task3 = PythonOperator(
                task_id="streaming_processing",
                python_callable=streaming_processing
            )

            task4 = PythonOperator(
                task_id="generate_report",
                python_callable=generate_report
            )

            task1 >> task2 >> task3 >> task4



data folder should exist
Open Airflow UI
Open browser:

    http://localhost:8081

    Login:
        Username: admin
        Password: admin


