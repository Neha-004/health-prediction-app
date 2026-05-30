import "bootstrap/dist/css/bootstrap.min.css";

function PatientTable({ patients, onEdit, onDelete }) {
  return (
    <table className="table table-striped">
      <thead>
        <tr>
          <th>Name</th>
          <th>DOB</th>
          <th>Email</th>
          <th>Glucose</th>
          <th>Haemoglobin</th>
          <th>Cholesterol</th>
          <th>Remarks</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        {patients.length === 0 ? (
          <tr>
            <td colSpan="8" className="text-center">No patients found</td>
          </tr>
        ) : (
          patients.map((patient) => (
            <tr key={patient.id}>
              <td>{patient.full_name}</td>
              <td>{patient.date_of_birth}</td>
              <td>{patient.email}</td>
              <td>{patient.glucose}</td>
              <td>{patient.haemoglobin}</td>
              <td>{patient.cholesterol}</td>
              <td>{patient.remarks || "-"}</td>
              <td>
                <button className="btn btn-sm btn-warning me-2" onClick={() => onEdit(patient)}>Edit</button>
                <button className="btn btn-sm btn-danger" onClick={() => onDelete(patient.id)}>Delete</button>
              </td>
            </tr>
          ))
        )}
      </tbody>
    </table>
  );
}

export default PatientTable;