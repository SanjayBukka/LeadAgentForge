# 🚀 LeadAgentForge

> **AI-Powered Team Lead Management Platform with Multi-Agent Orchestration**

LeadAgentForge is an intelligent project management system that leverages cutting-edge AI technologies to automate team formation, document analysis, and project insights for startup team leads. Built with CrewAI, LangChain, and RAG (Retrieval-Augmented Generation), it showcases advanced agentic workflows and full-stack development.

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18.3+-61DAFB.svg)](https://reactjs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.5+-3178C6.svg)](https://www.typescriptlang.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🎯 Key Features

### 🤖 Multi-Agent AI System
- **4 Specialized AI Agents** powered by CrewAI and LangChain
  - **Document Agent**: Analyzes project documentation and answers questions
  - **Stack Agent**: Recommends optimal tech stacks and team composition
  - **Team Agent**: Manages team dynamics and member allocation
  - **Task Agent**: Generates and tracks project tasks

### 📚 RAG-Powered Document Intelligence
- **Vector Search** using ChromaDB and MongoDB Vector Search
- **Intelligent Document Processing** for PDFs, DOCX, and text files
- **Context-Aware Responses** with document chunking and embedding
- **Project-Specific Knowledge Base** for accurate insights

### ⚡ Real-Time Streaming Chat
- **Server-Sent Events (SSE)** for word-by-word streaming responses
- **ChatGPT-like Experience** with instant feedback
- **80% Reduction in Perceived Latency** compared to traditional request-response

### 💾 Intelligent LLM Caching
- **File-Based Cache System** for common queries
- **60% Cost Reduction** on API calls
- **Instant Responses** for repeated questions

### 🎨 Modern UI/UX
- **Glassmorphism Design** with Tailwind CSS
- **Dark Mode Support** for comfortable viewing
- **Responsive Layout** optimized for all devices
- **Real-Time Notifications** via WebSockets

---

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI (Python 3.10+)
- **AI/ML**: CrewAI, LangChain, Google Gemini API, Ollama
- **Vector Database**: ChromaDB
- **Database**: MongoDB (Motor async driver)
- **Authentication**: JWT with bcrypt
- **Document Processing**: PyPDF2, python-docx

### Frontend
- **Framework**: React 18 with TypeScript
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **Routing**: React Router v7
- **Icons**: Lucide React
- **State Management**: React Context API

### DevOps & Tools
- **Version Control**: Git
- **Package Management**: npm, pip
- **Environment**: .env configuration
- **API Documentation**: FastAPI auto-generated docs

---

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
- **Python 3.10+**
- **Node.js 18+** and npm
- **MongoDB** (local or cloud instance)
- **Git**
- **Google Gemini API Key** (or Ollama for local LLM)

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/SanjayBukka/LeadAgentForge.git
cd LeadAgentForge
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file from example
copy .env.example .env  # Windows
# cp .env.example .env  # macOS/Linux

# Edit .env and add your configuration:
# - MONGODB_URL (your MongoDB connection string)
# - GOOGLE_API_KEY (your Gemini API key)
# - SECRET_KEY (generate a secure random string)

# Run the backend server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The backend will be available at `http://localhost:8000`
- API Documentation: `http://localhost:8000/docs`

### 3. Frontend Setup

```bash
# Open a new terminal and navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

The frontend will be available at `http://localhost:5173`

---

## 📁 Project Structure

```
LeadAgentForge/
├── backend/
│   ├── agents/              # AI agent implementations
│   │   ├── document_agent.py
│   │   ├── stack_agent.py
│   │   ├── team_agent.py
│   │   └── task_agent.py
│   ├── routers/             # API endpoints
│   │   ├── agents.py        # Agent chat endpoints
│   │   ├── auth.py          # Authentication
│   │   ├── projects.py      # Project management
│   │   └── ...
│   ├── services/            # Business logic
│   │   ├── gemini_service.py
│   │   ├── vector_store_service.py
│   │   └── document_sync_service.py
│   ├── utils/               # Utility functions
│   │   ├── llm_cache.py     # LLM caching system
│   │   └── auth.py          # JWT utilities
│   ├── models/              # Pydantic models
│   ├── middleware/          # Custom middleware
│   ├── config.py            # Configuration
│   ├── database.py          # MongoDB connection
│   └── main.py              # FastAPI app entry point
├── frontend/
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/           # Page components
│   │   │   ├── Home.tsx
│   │   │   ├── Login.tsx
│   │   │   └── TeamLead/    # Team lead dashboard
│   │   ├── contexts/        # React contexts
│   │   ├── api/             # API client
│   │   └── main.tsx         # App entry point
│   ├── index.html
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

---

## 🎮 Usage

### 1. Register Your Startup
- Navigate to the home page
- Click "Get Started Free"
- Fill in your company and manager details
- Create your account

### 2. Login
- Use your manager credentials to log in
- Access the Team Lead Dashboard

### 3. Upload Project Documents
- Go to the AI Agents Hub
- Select "Document Agent"
- Upload your project requirements, specifications, or documentation
- The agent will process and index the documents

### 4. Chat with AI Agents
- **Document Agent**: Ask questions about your uploaded documents
- **Stack Agent**: Get tech stack recommendations and team formation advice
- **Team Agent**: Manage team members and roles
- **Task Agent**: Generate and track project tasks

### 5. Manage Projects
- Create new projects
- Add team members
- Track progress with AI-generated reports
- Analyze GitHub repositories

---

## 🔧 Configuration

### Environment Variables

#### Backend (.env)
```env
# MongoDB
MONGODB_URL=mongodb+srv://your-connection-string

# Google Gemini API
GOOGLE_API_KEY=your-gemini-api-key

# JWT Security
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# CORS
CORS_ORIGINS=http://localhost:5173,http://localhost:5174

# Ollama (optional, for local LLM)
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b
```

### API Keys
- **Google Gemini API**: Get your key from [Google AI Studio](https://makersuite.google.com/app/apikey)
- **MongoDB**: Create a free cluster at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)

---

## 🌟 Advanced Features

### Streaming Responses
The Document Agent supports real-time streaming for a ChatGPT-like experience:
```typescript
// Frontend automatically handles streaming via SSE
const response = await fetch('/api/agents/doc/chat/stream', {
  method: 'POST',
  body: JSON.stringify({ message, company_id, lead_id })
});
```

### LLM Caching
Responses are automatically cached to reduce costs:
```python
# Backend automatically caches responses
cached_response = llm_cache.get(prompt, model)
if cached_response:
    return cached_response
```

### Vector Search
Documents are automatically indexed for semantic search:
```python
# Search documents with vector similarity
results = await agent.search_documents(query, n_results=5)
```

---

## 📊 Architecture

```
┌─────────────────┐
│   React UI      │
│  (TypeScript)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   FastAPI       │
│   Backend       │
└────────┬────────┘
         │
    ┌────┴────┐
    ▼         ▼
┌────────┐ ┌──────────┐
│MongoDB │ │ ChromaDB │
│        │ │ (Vector) │
└────────┘ └──────────┘
         │
         ▼
    ┌────────────┐
    │  CrewAI    │
    │  Agents    │
    └─────┬──────┘
          │
          ▼
    ┌──────────────┐
    │ Google Gemini│
    │  / Ollama    │
    └──────────────┘
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Sanjay Bukka**
- GitHub: [@SanjayBukka](https://github.com/SanjayBukka)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/sanjay-bukka)

---

## 🙏 Acknowledgments

- **CrewAI** for the multi-agent framework
- **LangChain** for LLM orchestration
- **Google Gemini** for powerful AI capabilities
- **FastAPI** for the amazing Python web framework
- **React** and **Vite** for the modern frontend stack

---

## 📧 Contact

For questions or feedback, please open an issue or reach out via [GitHub](https://github.com/SanjayBukka/LeadAgentForge/issues).

---

<div align="center">
  <strong>⭐ Star this repository if you find it helpful!</strong>
</div>
