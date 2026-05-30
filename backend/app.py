import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from google import genai
from database import init_db, get_db_connection

load_dotenv()

app = Flask(__name__)
CORS(app)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_NAME = "models/gemini-flash-latest"

init_db()


def generate_health_remarks(name, glucose, haemoglobin, cholesterol):
    """Use Gemini to generate AI health remarks based on patient vitals."""
    prompt = f"""
Based on these vitals, give ONE concise sentence (max 30 words) about health risk. No formatting.

Glucose: {glucose} mg/dL (Normal: 70-100)
Haemoglobin: {haemoglobin} g/dL (Normal: 12-17.5)
Cholesterol: {cholesterol} mg/dL (Normal: <200)
"""
    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
        )
        text = response.text.strip()
        words = text.split()[:30]
        return " ".join(words)
    except Exception:
        return "AI prediction currently unavailable."


# ── CREATE ──────────────────────────────────────────────────────────────────
@app.route("/patients", methods=["POST"])
def create_patient():
    data = request.get_json()

    required = ["full_name", "date_of_birth", "email", "glucose", "haemoglobin", "cholesterol"]
    for field in required:
        if field not in data or str(data[field]).strip() == "":
            return jsonify({"error": f"Missing required field: {field}"}), 400

    # Validate numeric fields
    try:
        glucose = float(data["glucose"])
        haemoglobin = float(data["haemoglobin"])
        cholesterol = float(data["cholesterol"])
    except (ValueError, TypeError):
        return jsonify({"error": "Glucose, haemoglobin, and cholesterol must be numeric."}), 400

    # Generate AI remarks
    remarks = generate_health_remarks(data["full_name"], glucose, haemoglobin, cholesterol)

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO patients (full_name, date_of_birth, email, glucose, haemoglobin, cholesterol, remarks)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (data["full_name"], data["date_of_birth"], data["email"],
         glucose, haemoglobin, cholesterol, remarks),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return jsonify({"message": "Patient created successfully.", "id": new_id, "remarks": remarks}), 201


# ── READ ALL ─────────────────────────────────────────────────────────────────
@app.route("/patients", methods=["GET"])
def get_patients():
    conn = get_db_connection()
    patients = conn.execute("SELECT * FROM patients ORDER BY id DESC").fetchall()
    conn.close()
    return jsonify([dict(p) for p in patients]), 200


# ── READ ONE ─────────────────────────────────────────────────────────────────
@app.route("/patients/<int:patient_id>", methods=["GET"])
def get_patient(patient_id):
    conn = get_db_connection()
    patient = conn.execute("SELECT * FROM patients WHERE id = ?", (patient_id,)).fetchone()
    conn.close()
    if patient is None:
        return jsonify({"error": "Patient not found."}), 404
    return jsonify(dict(patient)), 200


# ── UPDATE ───────────────────────────────────────────────────────────────────
@app.route("/patients/<int:patient_id>", methods=["PUT"])
def update_patient(patient_id):
    conn = get_db_connection()
    existing = conn.execute("SELECT * FROM patients WHERE id = ?", (patient_id,)).fetchone()
    if existing is None:
        conn.close()
        return jsonify({"error": "Patient not found."}), 404

    data = request.get_json()

    # Merge existing with new data
    full_name    = data.get("full_name",    existing["full_name"])
    date_of_birth= data.get("date_of_birth",existing["date_of_birth"])
    email        = data.get("email",        existing["email"])

    try:
        glucose      = float(data.get("glucose",      existing["glucose"]))
        haemoglobin  = float(data.get("haemoglobin",  existing["haemoglobin"]))
        cholesterol  = float(data.get("cholesterol",  existing["cholesterol"]))
    except (ValueError, TypeError):
        conn.close()
        return jsonify({"error": "Glucose, haemoglobin, and cholesterol must be numeric."}), 400

    # Re-generate AI remarks on update
    remarks = generate_health_remarks(full_name, glucose, haemoglobin, cholesterol)

    conn.execute(
        """
        UPDATE patients
        SET full_name=?, date_of_birth=?, email=?, glucose=?, haemoglobin=?, cholesterol=?, remarks=?
        WHERE id=?
        """,
        (full_name, date_of_birth, email, glucose, haemoglobin, cholesterol, remarks, patient_id),
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Patient updated successfully.", "remarks": remarks}), 200


# ── DELETE ───────────────────────────────────────────────────────────────────
@app.route("/patients/<int:patient_id>", methods=["DELETE"])
def delete_patient(patient_id):
    conn = get_db_connection()
    existing = conn.execute("SELECT * FROM patients WHERE id = ?", (patient_id,)).fetchone()
    if existing is None:
        conn.close()
        return jsonify({"error": "Patient not found."}), 404

    conn.execute("DELETE FROM patients WHERE id = ?", (patient_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Patient deleted successfully."}), 200


# ── HEALTH CHECK ─────────────────────────────────────────────────────────────
@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)