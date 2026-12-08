import { useEffect, useMemo, useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:8000/api";

const categories = [
  "Roads & Infrastructure", "Water Supply", "Electricity", "Sanitation",
  "Healthcare", "Education", "Traffic", "General Complaints"
];

function App() {
  const [page, setPage] = useState("Overview");
  const [stats, setStats] = useState(null);
  const [records, setRecords] = useState([]);
  const [feedback, setFeedback] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [search, setSearch] = useState("");
  const [submissions, setSubmissions] = useState([]);

  const loadSubmissions = async () => {
    try {
      const response = await axios.get(`${API}/submissions`);
      setSubmissions(response.data.records || []);
    } catch (error) {
      console.error("Could not load live submissions:", error);
    }
  };

  useEffect(() => {
    axios.get(`${API}/stats`).then(r => setStats(r.data)).catch(() => {});
    axios.get(`${API}/dataset`).then(r => setRecords(r.data.records || r.data)).catch(() => {});
    loadSubmissions();
  }, []);

  const analyze = async () => {
    if (!feedback.trim()) return;
    setLoading(true);
    setError("");
    setResult(null);
    try {
      const response = await axios.post(`${API}/analyze`, { text: feedback });
      setResult(response.data);
      loadSubmissions();
    } catch {
      setError("Backend connection nahi ho rahi. API server start karein.");
    } finally {
      setLoading(false);
    }
  };

  const deleteSubmission = async (index) => {
    if (!window.confirm("Are you sure you want to delete this submission?")) return;

    try {
      await axios.delete(`${API}/submissions/${index}`);
      await loadSubmissions();
      alert("Submission deleted successfully.");
    } catch (error) {
      alert("Could not delete submission. Please check the backend.");
    }
  };

  const deleteTrainingDataset = async () => {
    if (!window.confirm("Delete the original training dataset? A backup will be created.")) return;
    try {
      await axios.delete(`${API}/dataset`);
      setRecords([]);
      const response = await axios.get(`${API}/stats`);
      setStats(response.data);
      alert("Training dataset deleted. Backup created.");
    } catch (error) {
      alert("Dataset deletion failed. Check backend.");
    }
  };

  const clearSubmissionHistory = async () => {
    if (!window.confirm("Delete ALL live submission history? Training samples will remain safe.")) return;

    try {
      await axios.delete(`${API}/submissions`);
      await loadSubmissions();
      alert("Live submission history cleared successfully.");
    } catch (error) {
      alert("Could not clear submission history.");
    }
  };

  const filtered = useMemo(() => records.filter(r =>
    String(r.text || "").toLowerCase().includes(search.toLowerCase()) ||
    String(r.category || "").toLowerCase().includes(search.toLowerCase())
  ), [records, search]);

  const metric = (label, value, icon, note) => (
    <div className="col-6 col-xl-3">
      <div className="metric-card">
        <div className="metric-top"><span>{label}</span><i className={`bi ${icon}`} /></div>
        <div className="metric-value">{value ?? "—"}</div>
        <div className="metric-note">{note}</div>
      </div>
    </div>
  );

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon pakistan-flag"><span className="flag-stripe"></span><span className="flag-crescent">☾</span><span className="flag-star">★</span></div>
          <div><strong>Awaaz<span>360</span></strong><small>PAKISTAN · AI PLATFORM</small></div>
        </div>
        <div className="nav-label">WORKSPACE</div>
        {[
          ["Overview", "bi-grid-1x2"],
          ["Analyze Feedback", "bi-chat-square-text"],
          ["Dataset Explorer", "bi-database"]
        ].map(([name, icon]) => (
          <button key={name} className={`side-link ${page === name ? "active" : ""}`} onClick={() => setPage(name)}>
            <i className={`bi ${icon}`} /> {name}
            {page === name && <i className="bi bi-chevron-right ms-auto" />}
          </button>
        ))}
        <div className="sidebar-bottom">
          <div className="status-dot" />
          <div><b>AI SYSTEM</b><small>Multilingual engine</small></div>
          <span className="online">ONLINE</span>
        </div>
      </aside>

      <main className="main-area">
        <header className="topbar">
          <div><div className="eyebrow">PUNJAB · PAKISTAN</div><h5>{page}</h5></div>
          <div className="top-right"><span className="live-pill"><i /> SYSTEM READY</span><div className="avatar">AH</div></div>
        </header>

        <div className="content-area">
          {page === "Overview" && <>
            <section className="welcome-row">
              <div><div className="eyebrow">CITIZEN FEEDBACK INTELLIGENCE</div><h1>Every voice <em>matters.</em></h1><p>Understand public concerns through multilingual AI-powered analysis.</p></div>
              <button className="primary-btn" onClick={() => setPage("Analyze Feedback")}><i className="bi bi-plus-lg" /> Analyze feedback</button>
            </section>
            <div className="row g-3 mb-4">
              {metric("NO. OF FEEDBACK", stats?.total_samples ?? records.length, "bi-chat-left-text", "Feedback records")}
              {metric("CATEGORIES", stats?.total_categories ?? 8, "bi-grid", "Public service areas")}
              {metric("LANGUAGES", stats?.total_languages ?? 3, "bi-translate", "Urdu · English · Roman Urdu")}
              {metric("AI MODELS", "02", "bi-cpu", "Category + sentiment")}
            </div>
            <div className="row g-3">
              <div className="col-xl-7">
                <div className="panel h-100">
                  <div className="panel-heading"><div><span className="eyebrow">CLASSIFICATION</span><h5>Service categories</h5></div><span className="subtle-tag">8 CATEGORIES</span></div>
                  {categories.map((c, i) => {
                    const count = records.filter(r => r.category === c).length;
                    const pct = records.length ? Math.round(count / records.length * 100) : 0;
                    const icon = ({
                      "Roads & Infrastructure": "bi-cone-striped",
                      "Water Supply": "bi-droplet",
                      "Electricity": "bi-lightning-charge",
                      "Sanitation": "bi-recycle",
                      "Healthcare": "bi-heart-pulse",
                      "Education": "bi-mortarboard",
                      "Traffic": "bi-signpost-2",
                      "General Complaints": "bi-chat-dots"
                    })[c] || "bi-grid";
                    return (
                      <div className="bar-row category-card" key={c}>
                        <div className="category-card-top">
                          <div className="category-icon"><i className={`bi ${icon}`} /></div>
                          <div className="category-info">
                            <span>{c}</span>
                            <small>{pct}% of total feedback</small>
                          </div>
                          <b className="category-count">{count || "—"}</b>
                        </div>
                        <div className="bar-track">
                          <div style={{width: `${pct}%`}} />
                        </div>
                      </div>
                    );
                  })}
                </div>
              </div>
              <div className="col-xl-5">
                <div className="panel h-100">
                  <div className="panel-heading"><div><span className="eyebrow">LANGUAGE COVERAGE</span><h5>Multilingual dataset</h5></div><i className="bi bi-translate panel-icon" /></div>
                  {["English", "Urdu", "Roman Urdu"].map(lang => {
                    const count = records.filter(r => r.language === lang).length;
                    return <div className="language-row" key={lang}><div><span className="language-mark">{lang === "English" ? "EN" : lang === "Urdu" ? "UR" : "RU"}</span><b>{lang}</b></div><strong>{count || "—"}</strong></div>;
                  })}
                  <div className="dataset-note"><i className="bi bi-info-circle" /> Current development dataset contains synthetic examples, not verified real citizen submissions.</div>
                </div>
              </div>
            </div>
            <div className="bottom-banner"><div><span className="eyebrow">AWAaz360 · MISSION</span><h5>Turning public voices into actionable insight.</h5><p>Multilingual feedback intelligence for better public services.</p></div><i className="bi bi-soundwave banner-wave" /></div>
          </>}

          {page === "Analyze Feedback" && <>
            <div className="page-intro"><div className="eyebrow">NATURAL LANGUAGE PROCESSING</div><h2>Understand a <em>citizen's voice.</em></h2><p>Submit feedback in English, Urdu or Roman Urdu for AI-powered analysis.</p></div>
            <div className="row g-3">
              <div className="col-xl-7"><div className="panel">
                <div className="panel-heading"><div><span className="eyebrow">INPUT</span><h5>Feedback statement</h5></div><span className="subtle-tag">MULTILINGUAL</span></div>
                <textarea className="feedback-input" value={feedback} onChange={e => setFeedback(e.target.value)} placeholder="Example: Our street lights have not been working for several days..." />
                <div className="input-footer"><span>{feedback.length} characters</span><button className="primary-btn" onClick={analyze} disabled={loading || !feedback.trim()}>{loading ? "Analyzing..." : "Analyze feedback"} <i className="bi bi-arrow-right" /></button></div>
                {error && <div className="error-note">{error}</div>}
              </div></div>
              <div className="col-xl-5"><div className="panel result-panel">
                <span className="eyebrow">AI ANALYSIS</span><h5>Intelligence report</h5>
                {!result ? <div className="empty-state"><i className="bi bi-stars" /><b>Awaiting feedback</b><p>Your analysis results will appear here after submission.</p></div> :
                  <div className="result-list">
                    {[["Category", result.category, "bi-grid"],["Sentiment", result.sentiment, "bi-emoji-smile"],["Priority", result.priority, "bi-flag"],["Department", result.department, "bi-building"]].map(([label, value, icon]) => <div className="result-item" key={label}><span><i className={`bi ${icon}`} /> {label}</span><b>{value || "Not available"}</b></div>)}
                    {result.priority_reason && <p className="priority-reason">{result.priority_reason}</p>}
                    <div className="result-original"><small>ANALYZED TEXT</small><p>{result.text}</p></div>
                  </div>}
              </div></div>
            </div>
          </>}

          {page === "Dataset Explorer" && <>
            <div className="page-intro"><div className="eyebrow">DATA MANAGEMENT</div><h2>Explore the <em>dataset.</em></h2><p>Browse the feedback samples used in the current development environment.</p></div>
            <div className="panel">
              <div className="table-toolbar"><div><h5>Feedback records</h5><small>{filtered.length} records shown</small></div><div className="search-box"><i className="bi bi-search" /><input value={search} onChange={e => setSearch(e.target.value)} placeholder="Search feedback or category..." /></div></div>
              <div className="table-responsive"><table className="table data-table"><thead><tr><th>FEEDBACK</th><th>CATEGORY</th><th>LANGUAGE</th><th>SENTIMENT</th><th>PRIORITY</th></tr></thead><tbody>
                {filtered.slice(0, 100).map((r, i) => <tr key={r.id || i}><td className="feedback-cell">{r.text}</td><td>{r.category}</td><td>{r.language}</td><td><span className={`sentiment ${String(r.sentiment).toLowerCase()}`}>{r.sentiment}</span></td><td>{r.priority || "—"}</td></tr>)}
                {!filtered.length && <tr><td colSpan="5" className="text-center py-5">No matching records found.</td></tr>}
              </tbody></table></div>
            </div>

            <div className="panel mt-4">
              <div className="table-toolbar">
                <div>
                  <h5>Live Submissions</h5>
                  <small>{submissions.length} saved submissions</small>
                </div>
                <button
                  className="btn btn-danger btn-sm me-2"
                  onClick={deleteTrainingDataset}
                >
                  <i className="bi bi-database-x me-1" /> Delete Training Dataset
                </button>
                <button
                  className="btn btn-outline-danger btn-sm"
                  onClick={clearSubmissionHistory}
                  disabled={!submissions.length}
                >
                  <i className="bi bi-trash3 me-1" /> Clear History
                </button>
              </div>

              <div className="table-responsive">
                <table className="table data-table">
                  <thead>
                    <tr>
                      <th>FEEDBACK</th>
                      <th>CATEGORY</th>
                      <th>SENTIMENT</th>
                      <th>PRIORITY</th>
                      <th>ACTION</th>
                    </tr>
                  </thead>
                  <tbody>
                    {submissions.map((r) => (
                      <tr key={r.submission_index}>
                        <td className="feedback-cell">{r.text}</td>
                        <td>{r.category}</td>
                        <td>{r.sentiment}</td>
                        <td>{r.priority}</td>
                        <td>
                          <button
                            className="btn btn-outline-danger btn-sm"
                            onClick={() => deleteSubmission(r.submission_index)}
                          >
                            <i className="bi bi-trash me-1" /> Delete
                          </button>
                        </td>
                      </tr>
                    ))}
                    {!submissions.length && (
                      <tr>
                        <td colSpan="5" className="text-center py-4">
                          No live submissions available.
                        </td>
                      </tr>
                    )}
                  </tbody>
                </table>
              </div>
            </div>
          </>}
          <footer className="footer-note">AWAaz360 AI <span>·</span> DEVELOPMENT DEMO <span>·</span> SYNTHETIC DATASET</footer>
        </div>
      </main>
    </div>
  );
}

export default App;




