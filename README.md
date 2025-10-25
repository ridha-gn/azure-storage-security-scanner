🚀 Azure Storage Security Scanner

A cloud-based PaaS security tool that automatically scans Azure Storage Accounts to detect and fix public access misconfigurations — helping organizations prevent data breaches and maintain compliance.

🌍 Overview

Misconfigured Azure Storage Accounts are one of the most common cloud security issues.
This project provides an automated scanner and one-click remediation tool built on Azure PaaS services.

It detects storage accounts with public access enabled and automatically applies secure settings to protect your data.

🧠 Key Features

✅ Automated Scanning – Lists all Azure Storage Accounts and checks their public access settings.
✅ Risk Detection – Flags insecure accounts (public access enabled).
✅ One-Click Remediation – Instantly disables public access and enforces best practices.
✅ Visual Dashboard – Clear red/green indicators for each account’s status.
✅ Compliance Ready – Aligned with CIS and Azure Security Benchmarks.

🏗️ Architecture
+-------------------------+
|  User Web Interface     |
|  (Flask / FastAPI App)  |
+-----------+-------------+
            |
            ▼
+-------------------------+
|  Azure SDK for Python   |
|  (Management APIs)      |
+-----------+-------------+
            |
            ▼
+-------------------------+
|  Azure Storage Accounts |
|  - Check Public Access  |
|  - Enforce Security     |
+-------------------------+

🧰 Tech Stack

Platform: Microsoft Azure (PaaS)

Backend: Python (Flask or FastAPI)

Frontend: HTML + Bootstrap

SDKs: Azure SDK for Python (azure-mgmt-storage, azure-identity)

Deployment: Azure App Service
