# Project Star Trek

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Next.js](https://img.shields.io/badge/Next.js-14-black?style=flat-square&logo=next.js)](https://nextjs.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-pgvector-4169E1?style=flat-square&logo=postgresql&logoColor=white)](https://www.postgresql.org)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=flat-square&logo=docker&logoColor=white)](https://www.docker.com)

## Description

A mini narrative operating system for Star Trek: The Next Generation (TNG). This full-stack application enables ingesting TNG episode data, generating episode blueprints based on creative briefs, validating generated content, and performing vector-based search and retrieval for narrative elements.

## Features

- **Data Ingestion**: Load and process TNG episode data from CSV files
- **Blueprint Generation**: Create episode outlines and narratives from text briefs
- **Content Validation**: Validate generated blueprints for coherence and quality
- **Vector Search**: Semantic search through TNG content using embeddings
- **Web Interface**: Modern React-based UI for interacting with the system
- **Containerized Deployment**: Easy setup with Docker and Docker Compose

## Tech Stack

### Backend

- **FastAPI**: High-performance async web framework
- **Python 3.10+**: Core language
- **SQLAlchemy**: ORM for database operations
- **PostgreSQL + pgvector**: Vector database for embeddings
- **Pydantic**: Data validation and settings management

### Frontend

- **Next.js 14**: React framework with TypeScript
- **React 18**: UI library
- **TypeScript**: Type-safe JavaScript

### Infrastructure

- **Docker**: Containerization
- **Docker Compose**: Multi-service orchestration

## Installation

### Prerequisites

- Docker and Docker Compose installed
- Git

### Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/soneeee22000/Project-Star-Trek.git
   cd Project-Star-Trek
   ```

2. Start the application:

   ```bash
   docker compose up --build
   ```

3. Access the services:
   - **Web UI**: http://localhost:3000
   - **API**: http://localhost:8000
   - **API Docs**: http://localhost:8000/docs

## Usage

### API Endpoints

- `GET /health` - Health check
- `POST /ingest` - Ingest data from file
- `POST /blueprint` - Generate blueprint from brief
- `POST /validate` - Validate blueprint
- `POST /demo/run` - Generate and validate blueprint in one call

### Example Usage

```python
# Generate a blueprint
import requests

response = requests.post("http://localhost:8000/blueprint",
                        json={"brief": "A story about Data learning emotions", "k": 8})
blueprint = response.json()
```

## Project Structure

```
projectstartrek/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── main.py         # API routes
│   │   ├── db.py           # Database connection
│   │   ├── settings.py     # Configuration
│   │   ├── blueprint/      # Blueprint generation
│   │   ├── canon/          # Canonical data
│   │   ├── ingest/         # Data ingestion
│   │   ├── retrieval/      # Search and embeddings
│   │   └── validate/       # Validation logic
│   ├── sql/
│   │   └── init.sql        # Database schema
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/                # Next.js frontend
│   ├── app/
│   │   └── page.tsx        # Main page
│   ├── next.config.js
│   └── package.json
├── data/                    # Data files
├── docker-compose.yml       # Docker services
└── README.md
```

## Development

### Backend Development

1. Create virtual environment:

   ```bash
   cd backend
   python -m venv venv
   venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```

2. Run locally:
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend Development

1. Install dependencies:

   ```bash
   cd frontend
   npm install
   ```

2. Run development server:
   ```bash
   npm run dev
   ```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Inspired by Star Trek: The Next Generation
- Built with modern AI and vector search technologies</content>
  <parameter name="filePath">c:\Siloett\projectstartrek\README.md
