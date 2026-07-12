we have learned basics of Airflow

Learning Objectives
    XCom (task communication)
    Backfilling
    Error handling

XCom ( Cross Communication )
    What is XCom ?
        XCom allows tasks to exchange data with each other.
        Normally, tasks in Airflow are isolated
        XCom acts like a message-sharing system

    Task 1:
        Extract Total Sales Count
    
    Task 2:
        Use that count for validation

    Task 1 sends data -> Task 2 receives data

How XCom works
    Task A
        Pushes value
    XCom Storage
        Pulls value
    Task B

Push Data into XCom


    from airflow import DAG
    from airflow.operators.python import PythonOperator
    from datetime import datetime

    def push_data(ti):
        ti.xcom_push(key='message', value="Hello XCom")

    with DAG(
        dag_id='xcom_push_example',
        start_date=datetime(2025,1,1),
        schedule='@daily',
        catcup=False
    ) as dag:
        task1 = PythonOperator(
            task_id='push_task',
            python_callable=push_data
        )


Pull Data from XCom
    def pull_data(ti):
        value = ti.xcom_pull(
            task_ids='push_task',
            key='message'
        )

        print(value)

Complete Example:
    from airflow import DAG
    from airflow.operators.python import PythonOperator
    from datetime import datetime

    def push_data(ti):
        ti.xcom_push(key='name', value='Yuvan')

    def pull_data(ti):
        value = ti.xcom_pull(
            task_ids='push_task',
            key='name'
        )

        print(f"Received: {value}")

    with DAG(
        dag_id='xcom_example',
        start_date=datetime(2025, 1, 1),
        schedule='@daily',
        catchup=False
    ) as dag:

        task1 = PythonOperator(
            task_id='push_task',
            python_callable=push_data
        )

        task2 = PythonOperator(
            task_id='pull_task',
            python_callable=pull_data
        )

        task1 >> task2


Best Practices for XCom
    Use for small data only
    Don't pass huge dataset
    Use for metadata or status messages














You have now successfully:
    Installed Docker Desktop
    Started Apache Airflow in Docker
    Connected PostgreSQL
    Created a DAG
    Triggered workflow
    Viewed task logs
    Executed Python code inside Airflow