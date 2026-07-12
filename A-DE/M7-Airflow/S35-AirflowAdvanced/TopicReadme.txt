# Apache Airflow on Windows with Docker — Beginner Step-by-Step Guide

We will start from absolute zero.

No assumptions.

You only need:

* Windows
* Internet
* VS Code installed

By the end you will:

✅ Install Docker
✅ Run Airflow
✅ Open Airflow UI
✅ Create your first DAG
✅ Run it successfully

---

# 🎯 FINAL RESULT

You will open:

```text id="g6b8m2"
http://localhost:8081
```

and see Airflow running.

---

# PART 1 — Install Docker Desktop

---

# Step 1: Download Docker Desktop

Install Docker Desktop.

Download from:

[Docker Desktop Official Site](https://www.docker.com/products/docker-desktop/?utm_source=chatgpt.com)

Click:

```text id="t8kz4x"
Download for Windows
```

---

# Step 2: Install Docker Desktop

Run the installer.

IMPORTANT:

During installation:

✅ CHECK:

```text id="6j4vkp"
Use WSL 2 instead of Hyper-V
```

Then continue.

---

# Step 3: Restart Computer

Docker may ask you to restart Windows.

Do it.

---

# PART 2 — Start Docker

---

# Step 4: Open Docker Desktop

Search in Start Menu:

```text id="x8u1r5"
Docker Desktop
```

Open it.

WAIT patiently.

First startup can take 1–3 minutes.

---

# Step 5: Verify Docker is Running

Bottom-right system tray should show Docker icon.

Inside Docker Desktop you should see:

```text id="j3n7qd"
Engine running
```

---

# PART 3 — Verify Docker Installation

---

# Step 6: Open PowerShell

Press:

```text id="d4u0m1"
Windows + X
```

Choose:

```text id="f9v2qa"
Windows PowerShell
```

---

# Step 7: Verify Docker

Run:

```bash id="1e0o9z"
docker --version
```

Expected output:

```text id="8r2mqs"
Docker version ...
```

---

# Step 8: Verify Docker Compose

Run:

```bash id="2v9fhn"
docker compose version
```

Expected:

```text id="7k1uod"
Docker Compose version ...
```

---

# PART 4 — Create Airflow Project Folder

---

# Step 9: Create Folder

Create this folder manually:

```text id="y2n4pt"
C:\AirflowDocker
```

---

# Step 10: Open Folder in VS Code

Open Visual Studio Code.

Go to:

```text id="4m0rwj"
File → Open Folder
```

Open:

```text id="5u7scl"
C:\AirflowDocker
```

---

# PART 5 — Create docker-compose.yaml

---

# Step 11: Create File

Inside VS Code create:

```text id="v3p6nz"
docker-compose.yaml
```

IMPORTANT:

❌ NOT `.txt`

✅ Must end with:

```text id="1x8dlu"
.yaml
```

---

# Step 12: Paste This EXACT Code

```yaml id="3w0mke"
version: '3'

services:

  postgres:
    image: postgres:13
    environment:
      POSTGRES_USER: airflow
      POSTGRES_PASSWORD: airflow
      POSTGRES_DB: airflow

  airflow:
    image: apache/airflow:2.7.3
    depends_on:
      - postgres

    environment:
      AIRFLOW__CORE__EXECUTOR: SequentialExecutor
      AIRFLOW__DATABASE__SQL_ALCHEMY_CONN: postgresql+psycopg2://airflow:airflow@postgres/airflow

    ports:
      - "8081:8080"

    volumes:
      - ./dags:/opt/airflow/dags

    command: standalone
```

---

# Step 13: Save File

Press:

```text id="u1v9kf"
Ctrl + S
```

---

# PART 6 — Create DAG Folder

---

# Step 14: Create Folder

Inside:

```text id="9a2twd"
C:\AirflowDocker
```

Create folder:

```text id="0n5jrp"
dags
```

Final structure:

```text id="c2m8yx"
C:\AirflowDocker
│
├── docker-compose.yaml
└── dags
```

---

# PART 7 — Start Airflow

---

# Step 15: Open VS Code Terminal

In VS Code:

```text id="r4u7bo"
Terminal → New Terminal
```

---

# Step 16: Verify Folder

Terminal should show:

```text id="e0w1ph"
C:\AirflowDocker>
```

If not:

```bash id="5m7ytn"
cd C:\AirflowDocker
```

---

# Step 17: Start Airflow

Run:

```bash id="7q2xlu"
docker compose up
```

---

# IMPORTANT

FIRST RUN takes time.

Docker downloads:

* Airflow image
* PostgreSQL image

This may take several minutes.

Do NOT close terminal.

---

# Step 18: Wait Until Startup Completes

Eventually you should see messages like:

```text id="m9v3qe"
Listening at: http://0.0.0.0:8080
```

This means Airflow started successfully.

---

# PART 8 — Open Airflow UI

---

# Step 19: Open Browser

Visit:

```text id="6y1kdn"
http://localhost:8081
```

---

# Step 20: Login

Username:

```text id="3h9wbf"
airflow
```

Password:

```text id="2t7vpl"
airflow
```

---

# 🎉 Congratulations

Airflow is running successfully.

---

# PART 9 — Create Your First DAG

---

# Step 21: Create DAG File

Inside:

```text id="5r8qjx"
C:\AirflowDocker\dags
```

create:

```text id="0u6mne"
hello_airflow.py
```

---

# Step 22: Paste This Code

```python id="1f7vqs"
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def hello():
    print("Hello from Airflow Docker!")

with DAG(
    dag_id="hello_airflow",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False
) as dag:

    task1 = PythonOperator(
        task_id="hello_task",
        python_callable=hello
    )
```

---

# Step 23: Save File

Press:

```text id="8m3ykt"
Ctrl + S
```

---

# PART 10 — Run DAG

---

# Step 24: Refresh Browser

Go back to Airflow UI.

You should now see:

```text id="4x2nqa"
hello_airflow
```

---

# Step 25: Enable DAG

Turn ON the toggle switch.

---

# Step 26: Trigger DAG

Click:

```text id="9p6wru"
▶ Trigger DAG
```

---

# PART 11 — View Logs

---

# Step 27: Open DAG

Click DAG name.

---

# Step 28: Open Graph View

Click task box.

Then click:

```text id="6u0kpd"
Logs
```

You should see:

```text id="3e1mxy"
Hello from Airflow Docker!
```

---

# 🎉 SUCCESS

You just:

✅ Installed Docker
✅ Started Airflow
✅ Created DAG
✅ Triggered Workflow
✅ Viewed Logs

This is the real professional Airflow setup.

---

# Useful Commands

---

# Stop Airflow

In terminal:

```text id="7k4vbn"
Ctrl + C
```

---

# Start Again Later

```bash id="9f8xld"
cd C:\AirflowDocker
```

```bash id="2q7wma"
docker compose up
```

---

# Stop Containers Completely

```bash id="5d9vuc"
docker compose down
```

---

# Understanding What Happened

| Component      | Purpose                 |
| -------------- | ----------------------- |
| Docker         | Runs Linux containers   |
| PostgreSQL     | Stores Airflow metadata |
| Airflow        | Workflow orchestration  |
| DAG            | Workflow definition     |
| PythonOperator | Runs Python code        |

---

# Why Docker Was Necessary

Native Windows Airflow causes:

* `pwd` errors
* `fcntl` errors
* scheduler crashes

Docker solves this by running Linux internally.

This is also how companies run Airflow in production.
