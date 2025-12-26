 🐳 Dockerized SQL ETL Pipeline

![Docker](https://img.shields.io/badge/Docker-Containerization-blue) ![Python](https://img.shields.io/badge/Python-ETL-yellow) ![SQL Server](https://img.shields.io/badge/SQL_Server-Source-red)

 Project Overview
This project simulates a Production Data Engineering Worker. It is a Dockerized Python application that connects to a Microsoft SQL Server instance, extracts critical customer data, and archives it into a Data Lake using the Parquet format.

 Architecture
 Container: Debian 12 (Bookworm) with MS ODBC Drivers.
 Source: Microsoft SQL Server (connected via TCP/IP).
 Transformation: Python (Pandas/PyArrow) for metadata enrichment.
 Sink: Local Data Lake (Parquet partitioned by date).

 Key Features
 Environment Isolation: Runs consistently on any machine using Docker.
 Networking: Configured to communicate from Linux container to Windows Host (`host.docker.internal`).
 Security: Uses secure connection strings and environment-agnostic drivers.

 How to Run
1.  Build the Image:
    ```bash
    docker build -t bank-etl-worker .
    ```
2.  Run the Worker:
    ```bash
    docker run -v %cd%/data_lake:/app/data_lake --add-host=host.docker.internal:host-gateway bank-etl-worker
    ```