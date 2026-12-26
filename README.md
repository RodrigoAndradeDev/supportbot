# SupportBot

SupportBot is an intelligent customer support routing system that
combines Large Language Models (LLMs) with rule-based classification
to identify customer intentions and recommend the appropriate department.

## Overview

Incorrectly routed customer requests can increase response times,
operational costs, and customer dissatisfaction.

SupportBot addresses this problem by combining AI-powered intent
classification with a deterministic fallback mechanism, allowing the
application to remain operational when external AI services fail.

## Features

- AI-powered intent classification using Google Gemini
- Rule-based classification
- Automatic fallback mechanism
- Ambiguity detection and interactive department selection
- Input validation and normalization
- LLM output validation
- Prompt injection mitigation
- Secure API credential management
- HTTP exception handling
- Automated testing with Pytest

## Supported Departments

| Department | Responsibility |
|---|---|
| Financial | Payments, invoices and billing |
| Technical Support | System errors and technical issues |
| Account and Access | Registration, authentication and account recovery |
| Commercial | Products, services and pricing |
| General Support | Unclassified requests |

## Technologies

- Python
- Google Gemini API
- Requests
- Python-dotenv
- Pytest
- Git and GitHub

## Architecture

```mermaid
flowchart TD
    A[User Input] --> B[Input Validation]
    B --> C[Classification Service]
    C --> D[Gemini Classifier]
    D -->|Valid Response| E[Classification Result]
    D -->|Failure or Invalid Response| F[Rule-Based Classifier]
    F --> E
    E --> G[Department Selection]
```

## Project Structure

```text
SupportBot/
├── main.py
├── classificador.py
├── servico_classificacao.py
├── gemini_client.py
├── categorias.py
├── validador.py
├── prompts.py
├── config.py
├── tests/
│   ├── test_classificador.py
│   ├── test_validador.py
│   ├── test_gemini_client.py
│   └── test_servico_classificacao.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/RodrigoAndradeDev/supportbot.git
cd supportbot
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Never expose or commit API credentials.

SupportBot can operate using its rule-based classifier when the API
key is missing or the Gemini service is unavailable.

## Usage

```bash
python main.py
```

Example:

```text
Como eu posso ajudar?
Preciso de ajuda com meu boleto

Mensagem encaminhada para o setor financeiro
```

## Automated Testing

Run the test suite:

```bash
python -m pytest -v
```

Current results:

| Test Category | Passed |
|---|---:|
| Rule-based classification | 10 |
| Input validation | 8 |
| LLM output validation | 15 |
| Fallback and service orchestration | 8 |
| Total | 41 |

Tests use mocked AI responses and simulated failures to validate
application behavior without consuming API tokens.

Classification accuracy is evaluated separately.

## Security and Reliability

- Environment-based credential management
- Restricted classification categories
- LLM response validation
- Prompt injection mitigation
- HTTP request timeout
- Automatic fallback on expected failures

Prompt-based restrictions and output validation reduce risks but
do not guarantee complete protection against prompt injection.

The current application demonstrates routing decisions through a
command-line interface and does not dispatch requests to external
customer support systems.

Do not submit confidential customer information to the API.

## Roadmap

- [x] Rule-based classification
- [x] Automated testing
- [x] LLM integration
- [x] Prompt engineering
- [x] Structured response validation
- [x] Automatic fallback
- [ ] Classification accuracy evaluation
- [ ] Performance and token consumption analysis
- [ ] Security evaluation
- [ ] Web interface
- [ ] Cloud deployment

## Author

Rodrigo Andrade

Software Engineering

GitHub: https://github.com/RodrigoAndradeDev