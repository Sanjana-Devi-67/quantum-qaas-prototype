# ⚛️ Quantum-as-a-Service (QAAS) Prototype

A Quantum Optimization prototype demonstrating how **QAOA (Quantum Approximate Optimization Algorithm)** can be used to solve combinatorial optimization problems relevant to **Semiconductor Yield Optimization** and **Supply Chain Management**.

🌐 Live Demo: https://quantum-qaas-prototype.onrender.com

---

## 📌 Overview

This project showcases a cloud-based Quantum-as-a-Service (QAAS) architecture where:

- A classical optimization algorithm is executed
- A Quantum Approximate Optimization Algorithm (QAOA) is executed
- Results are compared in terms of:
  - Optimal solution
  - Minimum cost
  - Execution time
- A dynamic quantum circuit is generated
- A professional PDF report is produced

The platform demonstrates how quantum algorithms can be integrated into real-world enterprise workflows.

---

## 🧠 What This Demonstrates

- Binary optimization modeling
- Constraint conversion to QUBO
- QAOA circuit construction
- Classical vs Quantum performance comparison
- Dynamic quantum circuit visualization
- Automated technical report generation

---

## 🏭 Relevance to Semiconductor Industry

Semiconductor manufacturing involves complex optimization problems such as:

- Wafer-to-machine allocation  
- Yield gap reduction  
- Tool scheduling  
- Test route selection  
- Supply chain configuration  

These problems scale exponentially with size.

Quantum optimization algorithms like QAOA explore multiple states simultaneously using quantum superposition, offering potential advantages for large-scale combinatorial problems.

This prototype represents a foundational QAAS architecture for semiconductor process optimization.

---

## ⚙️ How It Works

1. User inputs warehouse/resource costs.
2. The system formulates a constrained binary optimization problem.
3. The problem is converted to QUBO form.
4. QAOA constructs a parameterized quantum circuit.
5. The circuit is simulated using Qiskit.
6. The lowest-energy state corresponds to the optimal configuration.
7. Results are displayed and exported as a PDF report.

---

## 📊 Features

- Classical Brute-Force Optimization
- Quantum Optimization using QAOA
- Dynamic Quantum Circuit Generation
- Interactive UI with Charts
- Warehouse Selection Visualization
- Execution Time Comparison
- Downloadable Professional PDF Report
- Cloud Deployment (Render)

---

## 🛠 Tech Stack

- Python
- Flask
- Qiskit
- Qiskit Optimization
- Qiskit Algorithms
- Matplotlib
- ReportLab
- Chart.js
- Gunicorn
- Render (Deployment)

---

## 📄 Example Output

- Optimal configuration selection
- Classical vs Quantum time comparison
- Generated QAOA circuit visualization
- Automated PDF technical report

---

## 🚀 Deployment

This application is deployed as a web service using:

- Gunicorn WSGI server
- Render cloud hosting

To run locally:

```bash
pip install -r requirements.txt
python api.py
Then open: 
http://127.0.0.1:5000
```

## 🔬 Future Improvements

- Multi-layer QAOA depth scaling  
- Larger problem size benchmarking  
- Performance scaling visualization  
- Real quantum hardware backend support  
- Microservice-based QAAS architecture  
- Enterprise dashboard integration  

---

## 📌 Disclaimer

This prototype runs on a **quantum simulator** and is intended for research and demonstration purposes.  
Performance on real quantum hardware may vary.
