import { useState } from "react";
import axios from "axios";

export default function App() {
  const [text, setText] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [lang, setLang] = useState("ta");
  const [count, setCount] = useState(0);

  const report = async () => {
    if (!text.trim()) return;
    setLoading(true);
    try {
      const res = await axios.post("http://localhost:8000/report", { text });
      setResult(res.data.analysis);
      setCount(c => c + 1);
    } catch (e) {
      setResult({ error: "Backend not connected. Start app.py first." });
    }
    setLoading(false);
  };

  const correct = async () => {
    if (!result) return;
    await axios.post("http://localhost:8000/correct", {
      input_tamil: text,
      input_english: result.response_english,
      hazard_type: result.hazard_type,
      severity: result.severity,
      response_tamil: result.response_tamil,
      response_english: result.response_english
    });
    alert("திருத்தம் பதிவு செய்யப்பட்டது! Dataset improved!");
  };

  const severityColor = (s) => {
    if (s === "critical") return "#ff4444";
    if (s === "medium") return "#ff8800";
    return "#00aa00";
  };

  return (
    <div style={{ minHeight: "100vh", background: "#0a0a0a", color: "white", fontFamily: "Arial" }}>
      
      {/* Header */}
      <div style={{ background: "#1a1a2e", padding: "20px", textAlign: "center", borderBottom: "2px solid #ff4444" }}>
        <h1 style={{ margin: 0, fontSize: "24px", color: "#ff4444" }}>
          🏭 தொழிற்சாலை பாதுகாப்பு AI
        </h1>
        <p style={{ margin: "5px 0 0", color: "#888", fontSize: "14px" }}>
          Factory Worker Safety Agent — Tamil Nadu
        </p>
        <div style={{ marginTop: "10px" }}>
          <button onClick={() => setLang("ta")} style={{ marginRight: "10px", padding: "5px 15px", background: lang === "ta" ? "#ff4444" : "#333", color: "white", border: "none", borderRadius: "5px", cursor: "pointer" }}>
            தமிழ்
          </button>
          <button onClick={() => setLang("en")} style={{ padding: "5px 15px", background: lang === "en" ? "#ff4444" : "#333", color: "white", border: "none", borderRadius: "5px", cursor: "pointer" }}>
            English
          </button>
        </div>
      </div>

      <div style={{ maxWidth: "600px", margin: "30px auto", padding: "0 20px" }}>

        {/* Dataset Counter */}
        <div style={{ background: "#1a1a2e", padding: "15px", borderRadius: "10px", marginBottom: "20px", textAlign: "center", border: "1px solid #333" }}>
          <p style={{ margin: 0, color: "#888", fontSize: "12px" }}>DATASET INTERACTIONS</p>
          <h2 style={{ margin: "5px 0", color: "#ff4444", fontSize: "36px" }}>{count}</h2>
          <p style={{ margin: 0, color: "#555", fontSize: "11px" }}>Powered by Adaptive Data by Adaption</p>
        </div>

        {/* Input */}
        <div style={{ background: "#1a1a2e", padding: "20px", borderRadius: "10px", marginBottom: "20px", border: "1px solid #333" }}>
          <label style={{ color: "#888", fontSize: "14px" }}>
            {lang === "ta" ? "அபாயத்தை தமிழில் தெரிவிக்கவும்:" : "Report hazard in Tamil or English:"}
          </label>
          <textarea
            value={text}
            onChange={e => setText(e.target.value)}
            placeholder={lang === "ta" ? "உதாரணம்: வெல்டிங் பகுதியில் நெருப்பு பிடித்தது" : "Example: Fire in welding area"}
            style={{ width: "100%", height: "100px", marginTop: "10px", padding: "10px", background: "#0a0a0a", color: "white", border: "1px solid #333", borderRadius: "8px", fontSize: "16px", resize: "none", boxSizing: "border-box" }}
          />
          <button
            onClick={report}
            disabled={loading}
            style={{ width: "100%", padding: "15px", marginTop: "10px", background: loading ? "#555" : "#ff4444", color: "white", border: "none", borderRadius: "8px", fontSize: "18px", cursor: loading ? "not-allowed" : "pointer", fontWeight: "bold" }}
          >
            {loading ? "⏳ பகுப்பாய்வு செய்கிறது..." : "🚨 " + (lang === "ta" ? "அபாயத்தை தெரிவி" : "Report Hazard")}
          </button>
        </div>

        {/* Result */}
        {result && !result.error && (
          <div style={{ background: "#1a1a2e", padding: "20px", borderRadius: "10px", border: `2px solid ${severityColor(result.severity)}` }}>
            
            <div style={{ display: "flex", justifyContent: "space-between", marginBottom: "15px" }}>
              <h3 style={{ margin: 0, color: severityColor(result.severity) }}>
                ⚠️ {result.hazard_type?.toUpperCase()}
              </h3>
              <span style={{ background: severityColor(result.severity), padding: "3px 10px", borderRadius: "20px", fontSize: "12px", fontWeight: "bold" }}>
                {result.severity?.toUpperCase()}
              </span>
            </div>

            <div style={{ background: "#0a0a0a", padding: "15px", borderRadius: "8px", marginBottom: "15px" }}>
              <p style={{ margin: "0 0 10px", color: "#ff8800", fontWeight: "bold" }}>தமிழில் பதில்:</p>
              <p style={{ margin: 0, fontSize: "18px", lineHeight: "1.6" }}>{result.response_tamil}</p>
            </div>

            <div style={{ background: "#0a0a0a", padding: "15px", borderRadius: "8px", marginBottom: "15px" }}>
              <p style={{ margin: "0 0 10px", color: "#4488ff", fontWeight: "bold" }}>Action Required:</p>
              <p style={{ margin: 0 }}>{result.action_needed}</p>
              <p style={{ margin: "5px 0 0", color: "#888" }}>{result.response_english}</p>
            </div>

            <button
              onClick={correct}
              style={{ width: "100%", padding: "10px", background: "#333", color: "#ff8800", border: "1px solid #ff8800", borderRadius: "8px", cursor: "pointer", fontSize: "14px" }}
            >
              ❌ {lang === "ta" ? "தவறு — திருத்தம் செய்" : "Wrong Response — Correct It (Improves Dataset)"}
            </button>
          </div>
        )}

        {result?.error && (
          <div style={{ background: "#330000", padding: "15px", borderRadius: "10px", color: "#ff4444" }}>
            {result.error}
          </div>
        )}

      </div>
    </div>
  );
}