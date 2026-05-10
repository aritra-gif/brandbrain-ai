# BrandBrain AI Architecture

```text
User
  ↓
Streamlit UI / FastAPI API
  ↓
BrandBrainAgent Python wrapper
  ↓
Microsoft AI Foundry Agent Service
  ↓
File Search Tool
  ↓
Foundry Vector Store
  ↓
Uploaded brand documents
```

## MVP Flow

1. Upload a brand document.
2. Create a vector store.
3. Upload and index the document.
4. Create a Microsoft AI Foundry agent with File Search enabled.
5. Ask brand-specific questions.
6. Generate grounded AI responses.
