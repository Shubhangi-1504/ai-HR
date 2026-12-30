
import { useState } from "react";
import {
  Cloud, RefreshCw, Search, Send, FileText,
  Sparkles, MessageSquare, Database, ShieldCheck,
  ArrowUpRight, CircleHelp, Plus, Menu, X
} from "lucide-react";
import "./App.css";

const API = "http://localhost:8000";

export default function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState(null);
  const [loading, setLoading] = useState(false);
  const [syncing, setSyncing] = useState(false);
  const [error, setError] = useState("");
  const [sidebarOpen, setSidebarOpen] = useState(false);

  const askNimbus = async (e) => {
    e.preventDefault();
    if (!question.trim() || loading) return;

    setLoading(true);
    setError("");
    setAnswer(null);

    try {
      const response = await fetch(`${API}/ask`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query: question, top_k: 3 }),
      });

      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || "Unable to get an answer.");
      }

      setAnswer(data);
    } catch (err) {
      setError(err.message || "Could not connect to Nimbus.");
    } finally {
      setLoading(false);
    }
  };

  const syncDrive = async () => {
    setSyncing(true);
    setError("");

    try {
      const response = await fetch(`${API}/sync-drive`, {
        method: "POST",
      });
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Drive sync failed.");
      }

      setError(data.message || "Google Drive sync completed.");
    } catch (err) {
      setError(err.message || "Could not sync Google Drive.");
    } finally {
      setSyncing(false);
    }
  };

  const suggestions = [
    "What is our refund policy?",
    "How many days of leave are employees entitled to?",
    "Explain the IT security guidelines.",
  ];

  return (
    <div className="app-shell">
      <aside className={`sidebar ${sidebarOpen ? "sidebar-open" : ""}`}>
        <div className="brand">
          <div className="brand-mark">N</div>
          <span>NIMBUS<span className="brand-period">.</span></span>
          <button className="mobile-close" onClick={() => setSidebarOpen(false)}>
            <X size={19} />
          </button>
        </div>

        <div className="sidebar-section">
          <p className="side-label">WORKSPACE</p>
          <button className="side-link active">
            <MessageSquare size={18} />
            Knowledge assistant
          </button>
        </div>

        <div className="sidebar-section">
          <p className="side-label">YOUR KNOWLEDGE</p>
          <div className="side-link">
            <Cloud size={18} />
            Google Drive
            <span className="connected-dot" />
          </div>
          <div className="side-link">
            <Database size={18} />
            Vector database
          </div>
        </div>

        <div className="sidebar-bottom">
          <div className="privacy-note">
            <ShieldCheck size={19} />
            <div>
              <strong>Private workspace</strong>
              <span>Local AI processing</span>
            </div>
          </div>
          <div className="engine-status">
            <span className="status-dot" />
            AI engine online
          </div>
          <p className="sidebar-version">NIMBUS · VERSION 1.0</p>
        </div>
      </aside>

      {sidebarOpen && (
        <button
          className="sidebar-backdrop"
          aria-label="Close navigation"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      <main className="main-content">
        <header className="topbar">
          <button className="mobile-menu" onClick={() => setSidebarOpen(true)}>
            <Menu size={21} />
          </button>
          <div>
            <p className="topbar-eyebrow">YOUR WORKSPACE</p>
            <h2>Knowledge assistant</h2>
          </div>
          <button
            className="sync-button"
            onClick={syncDrive}
            disabled={syncing}
          >
            <RefreshCw size={16} className={syncing ? "spin" : ""} />
            {syncing ? "Syncing..." : "Sync Google Drive"}
          </button>
        </header>

        <div className="workspace">
          <section className="welcome-section">
            <div className="welcome-icon">
              <Sparkles size={25} />
            </div>
            <p className="eyebrow">YOUR KNOWLEDGE, CONNECTED</p>
            <h1>Good questions deserve<br />
              <span>better answers.</span>
            </h1>
            <p className="welcome-description">
              Search your organisation's documents, find what matters,
              and get answers with the original sources attached.
            </p>
          </section>

          <section className="search-panel">
            <div className="search-heading">
              <div>
                <span className="search-icon"><Search size={18} /></span>
                <strong>Ask your knowledge base</strong>
              </div>
              <span className="powered-label">POWERED BY NIMBUS</span>
            </div>

            <form onSubmit={askNimbus}>
              <textarea
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                placeholder="Ask anything about your organisation..."
                rows={3}
                onKeyDown={(e) => {
                  if (e.key === "Enter" && !e.shiftKey) {
                    e.preventDefault();
                    askNimbus(e);
                  }
                }}
              />
              <div className="search-footer">
                <span>Press Enter to ask · Shift + Enter for a new line</span>
                <button
                  className="ask-button"
                  type="submit"
                  disabled={loading || !question.trim()}
                >
                  {loading ? "Thinking..." : "Ask Nimbus"}
                  <Send size={15} />
                </button>
              </div>
            </form>
          </section>

          {!answer && !loading && (
            <section className="suggestions-section">
              <div className="section-heading">
                <h3>Not sure where to start?</h3>
                <span>TRY ASKING</span>
              </div>
              <div className="suggestion-list">
                {suggestions.map((item, index) => (
                  <button
                    className="suggestion-card"
                    key={item}
                    onClick={() => setQuestion(item)}
                  >
                    <span className={`suggestion-number number-${index + 1}`}>
                      0{index + 1}
                    </span>
                    <span>{item}</span>
                    <ArrowUpRight size={17} />
                  </button>
                ))}
              </div>
            </section>
          )}

          {loading && (
            <div className="loading-card">
              <div className="loading-spinner" />
              <div>
                <strong>Finding the right information...</strong>
                <p>Nimbus is searching your indexed documents.</p>
              </div>
            </div>
          )}

          {error && (
            <div className="notice-card">
              <CircleHelp size={18} />
              <span>{error}</span>
            </div>
          )}

          {answer && (
            <section className="results-section">
              <div className="results-heading">
                <div>
                  <p className="eyebrow">NIMBUS RESPONSE</p>
                  <h2>Your answer</h2>
                </div>
                <span className="result-tag">
                  <span className="status-dot" /> Document grounded
                </span>
              </div>

              <article className="answer-card">
                <div className="answer-icon"><Sparkles size={19} /></div>
                <p>{answer.answer}</p>
              </article>

              <div className="sources-heading">
                <div>
                  <h3>Retrieved sources</h3>
                  <p>Documents used to generate this response</p>
                </div>
                <span>{answer.retrieved_chunks ?? answer.sources?.length ?? 0} chunks</span>
              </div>

              {answer.sources?.length ? (
                <div className="source-list">
                  {answer.sources.map((source, index) => (
                    <article className="source-card" key={`${source.file_name}-${index}`}>
                      <div className="file-icon"><FileText size={20} /></div>
                      <div className="source-info">
                        <strong>{source.file_name}</strong>
                        <span>{source.source_path || `Chunk ${source.chunk_id}`}</span>
                      </div>
                      <div className="source-score">
                        <strong>{(source.score * 100).toFixed(1)}%</strong>
                        <span>Similarity</span>
                      </div>
                    </article>
                  ))}
                </div>
              ) : (
                <p className="no-sources">No source documents were returned.</p>
              )}
            </section>
          )}

          <footer className="page-footer">
            <span>NIMBUS</span>
            <span>Thoughtful answers. Grounded in your knowledge.</span>
          </footer>
        </div>
      </main>
    </div>
  );
}
