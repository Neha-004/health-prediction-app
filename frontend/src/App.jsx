import { useState, useEffect } from "react";
import "bootstrap/dist/css/bootstrap.min.css";

import PatientForm from "./components/PatientForm";
import PatientTable from "./components/PatientTable";

import {
  createPatient,
  getPatients,
  updatePatient,
  deletePatient,
} from "./services/api";

function App() {
  const [patients, setPatients] = useState([]);
  const [editingPatient, setEditingPatient] = useState(null);
  const [message, setMessage] = useState("");

  const loadPatients = async () => {
    try {
      const data = await getPatients();
      setPatients(data);
    } catch (error) {
      console.error("Error loading patients:", error);
    }
  };

  useEffect(() => {
    loadPatients();
  }, []);

  const handleSubmit = async (patientData) => {
    try {
      if (editingPatient) {
        await updatePatient(editingPatient.id, patientData);
        setEditingPatient(null);
        setMessage("✅ Patient updated successfully!");
      } else {
        await createPatient(patientData);
        setMessage("✅ Patient added successfully!");
      }
      loadPatients();
    } catch (error) {
      console.error(error);
      setMessage(editingPatient ? "❌ Error updating patient" : "❌ Error adding patient");
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm("Delete patient?")) {
      try {
        await deletePatient(id);
        setMessage("✅ Patient deleted successfully!");
        loadPatients();
      } catch (error) {
        console.error(error);
        setMessage("❌ Error deleting patient");
      }
    }
  };

  return (
    <div className="container mt-4">
      <h1 className="text-center mb-4">
        Health Prediction App
      </h1>

      {message && (
        <div className="alert alert-info">
          {message}
        </div>
      )}

      <h2 className="mb-3">Patient Form</h2>

      <PatientForm onSubmit={handleSubmit} editingPatient={editingPatient} />

      <hr className="my-4" />

      <h2 className="mb-3">Patient Records Table</h2>

      <PatientTable
        patients={patients}
        onEdit={setEditingPatient}
        onDelete={handleDelete}
      />
    </div>
  );
}

export default App;