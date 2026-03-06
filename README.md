# Docker Selenium Grid Infrastructure

![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED.svg)
![Selenium Grid](https://img.shields.io/badge/Selenium-Grid_4-43B02A.svg)

## 📌 Project Overview
A crucial skill for a Senior QA Automation Engineer is managing testing infrastructure. This repository provides a scalable, containerized **Selenium Grid 4** environment using **Docker Compose**.

It allows testing frameworks (like Pytest, TestNG, etc.) to execute cross-browser GUI tests in parallel across Chrome, Firefox, and Edge nodes dynamically spun up via Docker.

## 🏗️ Folder Structure
```
docker-selenium-grid-base/
├── docker-compose.yml       # Definitions for Hub and Nodes (Browser Containers)
├── tests/
│   └── sample_grid_test.py  # A sample script proving remote execution capability
├── requirements.txt         # Python dependencies for the sample test
└── README.md
```

## 🚀 Tech Stack
- **Infrastructure**: Docker & Docker Compose
- **Grid Manager**: Selenium Grid 4 (Hub)
- **Execution Nodes**: Selenium Node Chrome/Firefox/Edge

## ⚙️ Local Setup & Execution

You must have [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.

1. **Clone the repository**:
   ```bash
   git clone https://github.com/talha10/docker-selenium-grid-base.git
   cd docker-selenium-grid-base
   ```

2. **Spin up the Grid**:
   ```bash
   docker-compose up -d
   ```
   *The `-d` flag runs the containers in detached mode.*

3. **Verify Grid Status**:
   Navigate your browser to `http://localhost:4444/ui/`. You should see the Selenium Grid Console displaying the connected browser nodes.

4. **Scale Nodes Dynamically** (e.g., scale to 3 Chrome nodes):
   ```bash
   docker-compose up -d --scale chrome=3
   ```

5. **Run Sample Test against Grid**:
   ```bash
   pip install -r requirements.txt
   pytest tests/sample_grid_test.py
   ```

6. **Tear down infrastructure**:
   ```bash
   docker-compose down
   ```

---

## 👤 Author
**Talha Khan** | Senior Software Quality Assurance Engineer  
[LinkedIn](https://www.linkedin.com/in/talha-khan-khattak/) | *Engineered for parallelized scale.*
