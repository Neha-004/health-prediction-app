import { useState, useEffect } from "react";

function PatientForm({ onSubmit, editingPatient }) {
  const [formData, setFormData] = useState({
    full_name: "",
    date_of_birth: "",
    email: "",
    glucose: "",
    haemoglobin: "",
    cholesterol: "",
  });

  useEffect(() => {
    if (editingPatient) {
      setFormData(editingPatient);
    }
  }, [editingPatient]);

  const validate = () => {
    const emailRegex = /\S+@\S+\.\S+/;

    if (formData.email && !emailRegex.test(formData.email)) {
      alert("Invalid Email");
      return false;
    }

    if (formData.date_of_birth && new Date(formData.date_of_birth) > new Date()) {
      alert("DOB cannot be future date");
      return false;
    }

    const glucose = Number(formData.glucose);
    const haemoglobin = Number(formData.haemoglobin);
    const cholesterol = Number(formData.cholesterol);

    if ((formData.glucose && glucose <= 0) ||
        (formData.haemoglobin && haemoglobin <= 0) ||
        (formData.cholesterol && cholesterol <= 0)) {
      alert("Values must be positive");
      return false;
    }

    return true;
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    if (!validate()) return;

    onSubmit(formData);

    if (!editingPatient) {
      setFormData({
        full_name: "",
        date_of_birth: "",
        email: "",
        glucose: "",
        haemoglobin: "",
        cholesterol: "",
      });
    }
  };

  return (
    <form onSubmit={handleSubmit} className="card p-4 shadow mb-4">
      <h4>{editingPatient ? "Edit Patient" : "Add Patient"}</h4>

      <input
        className="form-control mb-2"
        placeholder="Full Name"
        value={formData.full_name}
        onChange={(e) =>
          setFormData({ ...formData, full_name: e.target.value })
        }
        required
      />

      <input
        type="date"
        className="form-control mb-2"
        value={formData.date_of_birth}
        onChange={(e) =>
          setFormData({ ...formData, date_of_birth: e.target.value })
        }
        required
      />

      <input
        type="email"
        className="form-control mb-2"
        placeholder="Email"
        value={formData.email}
        onChange={(e) =>
          setFormData({ ...formData, email: e.target.value })
        }
        required
      />

      <input
        type="number"
        className="form-control mb-2"
        placeholder="Glucose"
        value={formData.glucose}
        onChange={(e) =>
          setFormData({ ...formData, glucose: e.target.value })
        }
        required
      />

      <input
        type="number"
        className="form-control mb-2"
        placeholder="Haemoglobin"
        value={formData.haemoglobin}
        onChange={(e) =>
          setFormData({ ...formData, haemoglobin: e.target.value })
        }
        required
      />

      <input
        type="number"
        className="form-control mb-3"
        placeholder="Cholesterol"
        value={formData.cholesterol}
        onChange={(e) =>
          setFormData({ ...formData, cholesterol: e.target.value })
        }
        required
      />

      <button className="btn btn-primary">
        {editingPatient ? "Update Patient" : "Add Patient"}
      </button>
    </form>
  );
}

export default PatientForm;