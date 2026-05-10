# BrandBrain AI

**BrandBrain AI** is a Microsoft AI Foundry-powered RAG application that analyzes uploaded brand documents and generates grounded content strategy recommendations.

It can help with:

- Brand voice analysis
- Content pillar generation
- Social media hooks
- Caption drafts
- Weekly content calendar ideas
- Audience pain point extraction
- Offer positioning summaries

## Tech Stack

- Microsoft AI Foundry
- Foundry Agent Service
- Foundry File Search Tool
- Python
- FastAPI
- Streamlit
- Azure Identity

## Architecture

```text
User
  ↓
Streamlit UI / FastAPI API
  ↓
BrandBrainAgent Python wrapper
  ↓
Microsoft AI Foundry Agent Service
  ↓
File Search Tool + Vector Store
  ↓
Uploaded brand documents
```

## Prerequisites

You need:

1. An Azure subscription
2. A Microsoft AI Foundry project
3. A deployed model in Microsoft AI Foundry
4. Azure CLI installed
5. Python 3.9+
6. Correct Azure permissions for Foundry and file upload

## Setup

Clone the repo:

```bash
git clone https://github.com/YOUR_USERNAME/brandbrain-ai.git
cd brandbrain-ai
```

Create and activate a virtual environment:

### Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\activate
```

### macOS/Linux

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create your environment file:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Update `.env`:

```env
FOUNDRY_PROJECT_ENDPOINT=https://your-resource-name.services.ai.azure.com/api/projects/your-project-name
MODEL_DEPLOYMENT_NAME=gpt-4.1-mini
AGENT_NAME=brandbrain-ai-agent
VECTOR_STORE_NAME=brandbrain-vector-store
```

Login to Azure:

```bash
az login
```

## Run CLI Test

```bash
python -m app.main
```

This uploads the sample brand document from `data/sample_brand_voice.txt`, creates a vector store, creates a Foundry agent, and asks it for content pillars.

## Run Streamlit App

```bash
streamlit run app/ui.py
```

Then upload a brand document and ask your agent a question.

## Run FastAPI Backend

```bash
uvicorn app.api:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

Use the `/setup` endpoint to upload a file, then `/ask` to ask questions.

## Example Questions

```text
Analyze this brand voice and suggest 5 content pillars.
```

```text
Create 10 Instagram Reel hooks based on this brand's positioning.
```

```text
Summarize the audience pain points from the uploaded document.
```

```text
Create a 7-day content calendar for this brand.
```

## Resume Summary

```text
Built a Microsoft AI Foundry-powered RAG agent that generates context-aware recommendations from uploaded brand documents using vector search, file retrieval, and Python/FastAPI APIs.
```

## Roadmap

- [x] Single document upload
- [x] Foundry vector store creation
- [x] File Search agent setup
- [x] CLI test script
- [x] Streamlit MVP UI
- [x] FastAPI backend
- [ ] Multiple document upload
- [ ] Persistent vector store tracking
- [ ] Source citation extraction
- [ ] Content calendar export
- [ ] Deployment on Azure App Service or Azure Container Apps
