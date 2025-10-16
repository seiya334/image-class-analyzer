import React, { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [imagePath, setImagePath] = useState("");
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [logs, setLogs] = useState([]);

  useEffect(() => {
    fetchLogs();
  }, []);

  const fetchLogs = async () => {
    try {
      const res = await fetch("http://localhost:8000/logs");
      if (!res.ok) throw new Error("Failed to fetch logs");
      const data = await res.json();
      setLogs(data);
    } catch (err) {
      console.error("Error fetching logs:", err);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResponse(null);

    try {
      const res = await fetch("http://localhost:8000/analyze", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ image_path: imagePath }),
      });

      if (!res.ok) {
        throw new Error(`HTTP error! status: ${res.status}`);
      }

      const data = await res.json();
      setResponse(data);
      setImagePath("");
      fetchLogs();
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <h1>Image Class Analyzer</h1>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          value={imagePath}
          onChange={(e) => setImagePath(e.target.value)}
          placeholder="Enter image path"
          required
        />
        <button type="submit" disabled={loading}>
          {loading ? "Loading..." : "Submit"}
        </button>
      </form>

      {error && <div className="error">Error: {error}</div>}

      {response && (
        <div className="response">
          <h2>Response</h2>
          <p>Success: {response.success ? "True" : "False"}</p>
          <p>Message: {response.message}</p>
          {response.success && response.estimated_data && (
            <div>
              <p>Class: {response.estimated_data.class_}</p>
              <p>Confidence: {response.estimated_data.confidence}</p>
            </div>
          )}
        </div>
      )}

      <div className="logs">
        <h2>Analysis History</h2>
        {logs.length === 0 ? (
          <p>No records yet</p>
        ) : (
          <div className="table-wrapper">
            <table>
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Image Path</th>
                  <th>Success</th>
                  <th>Message</th>
                  <th>Class</th>
                  <th>Confidence</th>
                  <th>Request Time</th>
                  <th>Response Time</th>
                </tr>
              </thead>
              <tbody>
                {logs.map((log) => (
                  <tr key={log.id}>
                    <td>{log.id}</td>
                    <td>{log.image_path}</td>
                    <td>{log.success ? "True" : "False"}</td>
                    <td>{log.message}</td>
                    <td>{log.class !== null ? log.class : "-"}</td>
                    <td>{log.confidence !== null ? log.confidence : "-"}</td>
                    <td>{new Date(log.request_timestamp).toLocaleString()}</td>
                    <td>{new Date(log.response_timestamp).toLocaleString()}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
