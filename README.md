
# EmergIQ

### AI-Powered Medical Emergency Response and Decision-Making Simulation Platform

EmergIQ is an interactive simulation platform designed to help learners improve their emergency response, clinical reasoning, and ethical decision-making skills through synthetic patient scenarios.

The platform combines gamified learning, decision-based simulations, and artificial intelligence to create an engaging learning experience. It evaluates learner decisions using Retrieval-Augmented Generation (RAG) and locally hosted Large Language Models (LLMs).


## Live Demo

🔗 https://emergiq.onrender.com

The hosted educational demo uses rubric-based evaluation
when the local Ollama-powered AI evaluator is unavailable.

## 🎥 Project Demonstration

🔗 [Watch EmergIQ Demo](https://drive.google.com/file/d/106r-Z3ZzaVW3WSk6U9u1R3buonEjVH0X/view?usp=sharing)

## Problem Statement

Traditional medical education often focuses on theoretical knowledge, while emergency situations require quick thinking, effective decision-making, and the ability to handle complex clinical and ethical challenges.

EmergIQ addresses this gap by providing a simulated environment where learners can practice emergency decision-making without putting real patients at risk.

## Objectives

- Bridge the gap between theoretical knowledge and practical decision-making.
- Provide an interactive and risk-free learning environment.
- Improve clinical reasoning and emergency response skills.
- Evaluate both clinical and ethical decisions.
- Enable continuous learning through personalized feedback.
- Support individual learning and collaborative assessments.

## Key Features

### 1. Interactive Emergency Simulation

Learners interact with synthetic patient scenarios and make decisions based on the patient's condition.

### 2. Decision-Based Game Engine

The simulation progresses based on the decisions made by the learner. Patient conditions and outcomes change according to predefined scenario logic.

### 3. Progressive Learning Levels

The platform includes five simulation levels that allow learners to explore different emergency scenarios and challenges.

### 4. AI-Powered Evaluation

A locally hosted LLM evaluates learner decisions and generates feedback based on relevant clinical protocols and ethical principles.

### 5. Retrieval-Augmented Generation (RAG)

The platform retrieves relevant information from a clinical knowledge base to support grounded AI evaluation.

### 6. Self-Learning Mode

Learners can independently practice scenarios, review their performance, and improve their decision-making skills.

### 7. Assessment Rooms

Users can create or join assessment rooms using unique room codes, enabling organized group assessments.

### 8. Timed Assessments

Time-based simulations encourage learners to make effective decisions under pressure.

### 9. Performance Dashboard

Learners can track their progress, assessment history, scores, and overall performance.

### 10. Leaderboard

Participants can compare their assessment performance with other learners.

### 11. PDF Report Generation

Detailed performance reports can be downloaded in PDF format for review and analysis.

## System Workflow

```mermaid
flowchart TD
    A[User Registration and Login] --> B[Select Learning Mode]
    B --> C[Self Learning]
    B --> D[Room Assessment]
    C --> E[Patient Scenario]
    D --> E
    E --> F[Learner Decision]
    F --> G[Simulation Engine]
    F --> H[RAG and AI Evaluation]
    G --> I[Patient Status Update]
    H --> J[Decision Feedback and Scoring]
    I --> K[Simulation Progression]
    J --> K
    K --> L[Performance Report]
```

## Game Engine

The game engine manages the core simulation workflow.

- Loads predefined patient scenarios from JSON files.
- Presents clinical and ethical decision-making challenges.
- Processes learner decisions.
- Updates simulated patient conditions and vital parameters.
- Controls scenario progression.
- Manages level availability and completion.
- Stores assessment results.

This approach allows the simulation to maintain consistent scenario logic while using AI for intelligent decision evaluation.

## AI and RAG Integration

EmergIQ uses Retrieval-Augmented Generation to support the evaluation process.

1. Clinical protocols are collected in JSON format.
2. Protocol information is divided into smaller text chunks.
3. The embedding model converts the text into vector representations.
4. ChromaDB stores the generated embeddings.
5. Relevant information is retrieved based on the scenario and learner decision.
6. The retrieved context is provided to the LLM.
7. The LLM generates structured evaluation and feedback.

The system also includes rubric-based evaluation as a fallback when the AI service is unavailable.

## Performance Evaluation

The platform evaluates learners using multiple performance factors:

- Clinical accuracy
- Response time
- Response efficiency
- Ethical reasoning
- Simulated patient outcome

These factors contribute to the overall assessment report.

## Technology Stack

| Technology | Purpose |
|---|---|
| HTML | Web page structure |
| CSS | Styling and responsive design |
| JavaScript | Frontend interactivity |
| Python | Backend and simulation logic |
| Flask | Web application framework |
| MySQL | Database management |
| SQLAlchemy | Database interaction |
| Ollama | Local LLM integration |
| Llama 3.2 1B | AI-powered evaluation |
| Nomic Embed Text | Text embeddings |
| ChromaDB | Vector storage and retrieval |
| ReportLab | PDF report generation |

## Project Structure

```text
EmergIQ/
│
├── app/
│   ├── auth/
│   ├── dashboard/
│   ├── evaluator/
│   ├── game/
│   ├── rooms/
│   ├── static/
│   ├── templates/
│   ├── config.py
│   └── extensions.py
│
├── data/
│   ├── protocols/
│   └── scenarios/
│
├── database/
│   ├── schema.sql
│   ├── migration_v2.sql
│   └── seed_data.sql
│
├── rag/
│   ├── build_index.py
│   └── requirements_check.py
│
├── tests/
├── requirements.txt
├── .gitignore
├── README.md
└── run.py
```

## Installation and Setup

### Prerequisites

- Python
- MySQL Server
- Ollama
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/keerty318/EmergIQ.git
cd EmergIQ
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Database configuration

Create a MySQL database named `emergiq` and import the schema provided in `database/schema.sql`.

Create a `.env` file in the project root directory:

```env
SECRET_KEY=your_secret_key
DATABASE_URL=mysql+mysqlconnector://username:password@localhost/emergiq
OLLAMA_HOST=http://localhost:11434
CHROMA_PATH=./rag/chroma_db
```

Replace the placeholder values with your local configuration.

### Step 5: Download the Ollama models

```bash
ollama pull llama3.2:1b
ollama pull nomic-embed-text
```

### Step 6: Build the vector index

```bash
python -m rag.build_index
```

### Step 7: Run the application

```bash
python run.py
```

Open the application in your browser:

http://localhost:5000

## Potential Applications

- Medical education
- Emergency response training
- Clinical decision-making practice
- Simulation-based learning
- Group assessments
- Healthcare education research

## Future Enhancements

- More diverse emergency scenarios
- Adaptive difficulty levels
- Multilingual support
- Advanced performance analytics
- Voice-based interaction
- Expanded clinical knowledge base
- Mobile application support

## Project Background

EmergIQ was collaboratively developed as part of a hackathon to explore the integration of artificial intelligence, gamification, and simulation-based learning in healthcare education.

## Disclaimer

EmergIQ is an educational prototype. It uses synthetic patient scenarios and is not intended to replace professional medical training, clinical judgment, diagnosis, or real-world emergency response systems.
