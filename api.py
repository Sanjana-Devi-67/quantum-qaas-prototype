import time
from flask import Flask, request, jsonify, render_template
from quantum_engine import quantum_warehouse_optimization
from classical_engine import classical_warehouse_optimization
from quantum_engine import generate_qaoa_circuit_image
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/optimize", methods=["POST"])
def optimize():
    data = request.json
    costs = data.get("costs")

    # Classical timing
    start_classical = time.time()
    classical_result = classical_warehouse_optimization(costs)
    classical_time = time.time() - start_classical

    # Quantum timing
    start_quantum = time.time()
    quantum_result = quantum_warehouse_optimization(costs)
    generate_qaoa_circuit_image(costs)
    quantum_time = time.time() - start_quantum

    return jsonify({
        "input_costs": costs,
        "classical_result": classical_result,
        "quantum_result": quantum_result,
        "classical_time": classical_time,
        "quantum_time": quantum_time,
        "circuit_image": "/static/qaoa_circuit.png"
    })

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import os

@app.route("/download_pdf", methods=["POST"])
def download_pdf():

    data = request.json

    os.makedirs("static", exist_ok=True)
    pdf_path = "static/QAAS_Report.pdf"

    doc = SimpleDocTemplate(pdf_path)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("<b>Quantum-as-a-Service Optimization Report</b>", styles["Title"]))
    elements.append(Spacer(1, 0.3 * inch))

    elements.append(Paragraph(f"Input Costs: {data['input_costs']}", styles["Normal"]))
    elements.append(Spacer(1, 0.2 * inch))

    elements.append(Paragraph("<b>Classical Results</b>", styles["Heading2"]))
    elements.append(Paragraph(f"Solution: {data['classical_result']['solution']}", styles["Normal"]))
    elements.append(Paragraph(f"Cost: {data['classical_result']['minimum_cost']}", styles["Normal"]))
    elements.append(Paragraph(f"Execution Time: {data['classical_time']}", styles["Normal"]))
    elements.append(Spacer(1, 0.3 * inch))

    elements.append(Paragraph("<b>Quantum Results (QAOA)</b>", styles["Heading2"]))
    elements.append(Paragraph(f"Solution: {data['quantum_result']['solution']}", styles["Normal"]))
    elements.append(Paragraph(f"Cost: {data['quantum_result']['minimum_cost']}", styles["Normal"]))
    elements.append(Paragraph(f"Execution Time: {data['quantum_time']}", styles["Normal"]))
    elements.append(Spacer(1, 0.4 * inch))

    # Add circuit image to PDF
    image_path = "static/qaoa_circuit.png"
    if os.path.exists(image_path):
        elements.append(Paragraph("<b>QAOA Circuit Diagram</b>", styles["Heading2"]))
        elements.append(Spacer(1, 0.2 * inch))
        elements.append(Image(image_path, width=5*inch, height=3*inch))

    doc.build(elements)

    return jsonify({"pdf_url": "/static/QAAS_Report.pdf"})


if __name__ == "__main__":
    app.run(debug=True)
