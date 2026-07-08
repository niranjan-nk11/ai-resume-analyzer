import { useState, useEffect } from "react";
import axios from "axios";

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    const response = await axios.get("http://127.0.0.1:8000/history");
    setHistory(response.data);
  };

  const handleUpload = async () => {
    if (!file) {
      alert("Please select a resume");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    const response = await axios.post(
      "http://127.0.0.1:8000/upload",
      formData
    );

    setResult(response.data);

    // Refresh history after upload
    fetchHistory();
  };

  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <div className="max-w-4xl mx-auto bg-white shadow-lg rounded-lg p-6">
        <h1 className="text-3xl font-bold text-center mb-6">
          AI Resume Analyzer
        </h1>

        <input
          type="file"
          onChange={(e) => setFile(e.target.files[0])}
          className="mb-4"
        />

        <button
          onClick={handleUpload}
          className="bg-blue-600 text-white px-4 py-2 rounded"
        >
          Analyze Resume
        </button>

        {result && (
          <div className="mt-8">
            <h2 className="text-xl font-semibold">ATS Score</h2>

            <div className="w-full bg-gray-300 rounded-full h-6 mt-2">
              <div
                className="bg-green-500 h-6 rounded-full text-white text-center"
                style={{ width: `${result.ats_analysis.ats_score}%` }}
              >
                {result.ats_analysis.ats_score}%
              </div>
            </div>

            <h2 className="text-xl font-semibold mt-4">Skills Found</h2>
            <div className="flex flex-wrap gap-2 mt-2">
              {result.skills_found.map((skill, index) => (
                <span
                  key={index}
                  className="bg-green-200 text-green-800 px-3 py-1 rounded-full"
                >
                  {skill}
                </span>
              ))}
            </div>

            <h2 className="text-xl font-semibold mt-4">Missing Skills</h2>
            <div className="flex flex-wrap gap-2 mt-2">
              {result.ats_analysis.missing_skills.map((skill, index) => (
                <span
                  key={index}
                  className="bg-red-200 text-red-800 px-3 py-1 rounded-full"
                >
                  {skill}
                </span>
              ))}
            </div>

            <h2 className="text-xl font-semibold mt-4">
              Best Matching Role
            </h2>
            <p>{result.best_matching_role}</p>
          </div>
        )}

        {/* History Section */}
        <div className="mt-10">
          <h2 className="text-2xl font-bold mb-4">Analysis History</h2>

          {history.map((item, index) => (
            <div
              key={index}
              className="bg-gray-50 border rounded-lg p-4 mb-4"
            >
              <p>
                <strong>ATS Score:</strong> {item.ats_analysis.ats_score}%
              </p>

              <p>
                <strong>Best Role:</strong> {item.best_matching_role}
              </p>

              <p>
                <strong>Skills Found:</strong>{" "}
                {item.skills_found.length > 0
                  ? item.skills_found.join(", ")
                  : "None"}
              </p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default App;