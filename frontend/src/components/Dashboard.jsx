import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Activity, TrendingUp, AlertTriangle, FileText } from 'lucide-react';

const Dashboard = () => {
  const [ticker, setTicker] = useState('');
  const [loading, setLoading] = useState(false);
  const [taskId, setTaskId] = useState(null);
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');

  const handleAnalyze = async (e) => {
    e.preventDefault();
    if (!ticker) return;
    
    setLoading(true);
    setResult(null);
    setError('');
    
    try {
      const res = await axios.post('/api/analyze', { ticker: ticker.toUpperCase() });
      setTaskId(res.data.task_id);
    } catch (err) {
      setError('Failed to start analysis. Ensure backend is running.');
      setLoading(false);
    }
  };

  useEffect(() => {
    let interval;
    if (taskId && loading) {
      interval = setInterval(async () => {
        try {
          const res = await axios.get(`/api/status/${taskId}`);
          if (res.data.status === 'completed') {
            setResult(res.data.result);
            setLoading(false);
            clearInterval(interval);
          } else if (res.data.status === 'failed') {
            setError(res.data.error || 'Analysis failed.');
            setLoading(false);
            clearInterval(interval);
          }
        } catch (err) {
          console.error(err);
        }
      }, 2000);
    }
    return () => clearInterval(interval);
  }, [taskId, loading]);

  return (
    <div className="container">
      <header className="header">
        <h1>AI Financial Analyst</h1>
        <p>Enterprise-grade Multi-Agent Market Intelligence</p>
      </header>

      <form className="search-section" onSubmit={handleAnalyze}>
        <input 
          type="text" 
          className="search-input" 
          placeholder="Enter Stock Ticker (e.g. AAPL, TSLA)" 
          value={ticker}
          onChange={(e) => setTicker(e.target.value)}
          disabled={loading}
        />
        <button type="submit" className="btn" disabled={loading || !ticker}>
          {loading ? 'Analyzing...' : 'Analyze Now'}
        </button>
      </form>

      {error && (
        <div style={{ color: 'var(--danger)', textAlign: 'center', marginBottom: '1rem' }}>
          {error}
        </div>
      )}

      {loading && (
        <div className="progress-container">
          <div className="spinner"></div>
          <p>Agents are currently researching and analyzing {ticker.toUpperCase()}...</p>
        </div>
      )}

      {result && (
        <div className="dashboard-grid">
          <div className="card" style={{ animationDelay: '0.1s' }}>
            <h3 className="card-title"><Activity size={18} /> Recommendation</h3>
            <div className={`stat-value ${result.recommendation?.toLowerCase()}`}>
              {result.recommendation || 'N/A'}
            </div>
            <p style={{ color: 'var(--text-muted)' }}>Based on multi-agent synthesis</p>
          </div>

          <div className="card" style={{ animationDelay: '0.2s' }}>
            <h3 className="card-title"><AlertTriangle size={18} /> Risk Score</h3>
            <div className="stat-value">
              {result.risk_score ? result.risk_score.toFixed(1) : '0'}/100
            </div>
            <p style={{ color: 'var(--text-muted)' }}>Lower is safer</p>
          </div>

          <div className="card" style={{ animationDelay: '0.3s' }}>
            <h3 className="card-title"><TrendingUp size={18} /> Target Asset</h3>
            <div className="stat-value" style={{ color: 'var(--primary)' }}>
              {result.ticker}
            </div>
            <p style={{ color: 'var(--text-muted)' }}>Analyzed via Delta Lake & LangGraph</p>
          </div>

          <div className="card" style={{ animationDelay: '0.4s' }}>
            <h3 className="card-title"><FileText size={18} /> Executive Report</h3>
            <p style={{ marginBottom: '1rem', color: 'var(--text-muted)' }}>
              A comprehensive PDF report has been generated containing detailed risk breakdown, news sentiment analysis, and financial metrics.
            </p>
            <a href="#" onClick={(e) => { e.preventDefault(); alert("In a production app, this would download: " + result.report_path); }} className="report-link">
              Download PDF Report →
            </a>
          </div>
        </div>
      )}
    </div>
  );
};

export default Dashboard;
