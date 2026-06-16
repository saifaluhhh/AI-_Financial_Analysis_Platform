# Multi-Agent AI Financial Analysis Platform

An enterprise-grade platform built with LangGraph, FastAPI, React, and Databricks Delta Lake.

## Architecture

- **Backend**: FastAPI web server orchestrating a LangGraph multi-agent workflow.
  - **Data Agent**: Fetches historical stock data and writes it to a Delta Lake.
  - **Research Agent**: Analyzes recent news sentiment.
  - **Risk Agent**: Computes risk metrics based on sentiment and fundamentals.
  - **Report Agent**: Synthesizes a final recommendation and generates a PDF report.
- **Database**: Local Databricks Delta Lake (`deltalake` Python package).
- **Frontend**: React + Vite dashboard styled with custom, vibrant aesthetics.

## Deployment Guide

### Prerequisites
- Docker and Docker Compose installed.

### Running Locally

1. Navigate to the root directory:
   ```bash
   cd financial-analysis-platform
   ```

2. Build and start the containers:
   ```bash
   docker-compose up --build
   ```

3. Access the application:
   - **Frontend**: http://localhost:5173
   - **Backend API Docs**: http://localhost:8000/docs

### Usage
- Enter a stock ticker (e.g., AAPL) in the dashboard.
- The multi-agent workflow will process the request asynchronously.
- The frontend will poll the backend for status and display the results once complete.
- Reports and Delta Lake tables will be saved to your local filesystem via Docker volumes (`backend/reports` and `backend/delta_tables`).
