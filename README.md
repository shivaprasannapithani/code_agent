# Code Agent

An AI-powered code generation and development assistant designed to help developers generate, work with, and manage code through an interactive application.

The project consists of a **Python backend** and a **frontend application**, providing a foundation for building an AI-assisted software development workflow.

## 🚀 Features

* AI-assisted code generation
* Interactive frontend for communicating with the code agent
* Python-based backend
* Separation of frontend and backend components
* Extensible architecture for adding AI-powered development capabilities
* Dependency management through `requirements.txt`

## 🛠️ Tech Stack

### Backend

* Python
* AI/LLM integration
* REST API

### Frontend

* Modern web frontend
* API-based communication with the backend

## 📁 Project Structure

```text
code_agent/
│
├── backend/
│   └── Backend application and API logic
│
├── frontend/
│   └── Frontend application
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Getting Started

### Prerequisites

Make sure you have the following installed:

* Python 3.10+
* Node.js and npm
* Git

### 1. Clone the Repository

```bash
git clone https://github.com/shivaprasannapithani/code_agent.git
cd code_agent
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -r ../requirements.txt
```

Start the backend application using the project's configured entry point.

## 💻 Frontend Setup

Open a new terminal and navigate to the frontend:

```bash
cd frontend
```

Install the frontend dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

The frontend will communicate with the backend through the configured API endpoints.

## 🔑 Environment Variables

If the application requires API keys or other configuration values, create a `.env` file and configure the required environment variables.

Example:

```env
API_KEY=your_api_key
```

> Never commit API keys, credentials, or other secrets to the repository.

## 🧩 Architecture

The application follows a client-server architecture:

```text
┌──────────────────────┐
│      Frontend        │
│                      │
│  User Interface      │
│  Code Interaction    │
└──────────┬───────────┘
           │
           │ HTTP / API
           ▼
┌──────────────────────┐
│       Backend        │
│                      │
│  API Layer           │
│  Agent Logic         │
│  AI Integration      │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│     AI / LLM Layer   │
│                      │
│  Code Generation     │
│  Reasoning           │
└──────────────────────┘
```

## 🎯 Use Cases

Code Agent can be used to assist developers with tasks such as:

* Generating code from natural-language requirements
* Understanding existing code
* Improving development productivity
* Experimenting with AI-assisted programming
* Building automated developer workflows
* Extending AI agents with additional development tools

## 🔮 Future Enhancements

Potential improvements include:

* Multi-agent workflows
* Codebase-aware code generation
* Automated debugging
* Code review assistance
* Test-case generation
* Git integration
* File-level code modifications
* Code execution and validation
* Conversation history
* Project-level context management
* Support for multiple LLM providers

## 📌 Repository

**GitHub:**
https://github.com/shivaprasannapithani/code_agent

## 👨‍💻 Author

**Shivaprasanna Pithani**

GitHub:
https://github.com/shivaprasannapithani

## 📄 License

This project is currently intended for development and learning purposes.
