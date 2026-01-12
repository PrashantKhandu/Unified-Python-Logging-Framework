## **Project: Unified Python Logging Framework**

#### *Production-Ready Centralized Logging System for Scalable Applications*



###### Problem Statement-

* Large-scale data pipelines suffer from poor visibility, difficult debugging, and lack of centralized logging. This causes production failures, SLA breaches and delayed root cause analysis.



###### Overview

* This project provides a centralized, structured logging framework built using Python logging, telemetry framework in Python
* Reduced debugging time by 60%
* Production-ready ETL observability solution
* Supports Software Development, Application Development with PySpark, Python scripts, Custom Classes-Functions & FAST APIs and many more.
* Logging is the backbone of production data systems. This project demonstrates real-world engineering practices beyond basic scripts and shows strong system design maturity.


###### Tools, Libraries, Languages, File Formats-

1. Python Programming Language
2. Python-Logging
3. VSCode (Code-Editor)
4. File Formats
   -- test.ini
   -- test.conf
   -- test.py
   -- test.log
   -- test.txt


#### Architecture-
   Application Layer
   	    ↓
   Structured Logger
   	    ↓
      Log Files
   	    ↓
   Monitoring Mechanism



#### Basic Set-up-
pip install -r requirements.txt / logging

#### Python Version
python3.12

### Project Structure
   project/
   │
   ├── logger/
   │   ├── formatter.py
   │   ├── handlers.py
   │   └── config.py
   ├── config/
   ├── logs/
   ├── main.py
   └── README.md


### Features-
- Single line structure log statement
- File rotation
- Error & exception tracking
- Telemetry hooks
- Request tracing
- Multi-environment support
