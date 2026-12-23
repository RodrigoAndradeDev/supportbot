
# SupportBot

Automated customer support triage system designed to classify customer requests, resolve ambiguous intents, and route messages to the appropriate department.

## Overview

SupportBot addresses a common operational challenge in customer service: the manual classification and routing of incoming requests.

The system uses a deterministic classification engine based on keyword scoring, with planned integration of Large Language Models (LLMs) to improve contextual understanding and classification capabilities.

The architecture prioritizes reliability, maintainability, extensibility, and measurable performance.

## Objectives

- Automate customer support request classification.
- Reduce manual message triage.
- Identify and resolve ambiguous customer intents.
- Improve request routing accuracy.
- Ensure system reliability through automated testing.
- Enable integration with AI-powered classification models.

## Features

- Interactive command-line interface.
- Message normalization and validation.
- Keyword-based intent recognition.
- Score-based classification engine.
- Ambiguity detection and resolution.
- Interactive department selection.
- Input validation and exception handling.
- Modular and extensible architecture.
- Automated parameterized unit tests.

## Supported Departments

| Department | Responsibilities |
|---|---|
| Finance | Payments, invoices, billing and transactions. |
| Technical Support | Errors, bugs, failures and technical issues. |
| Account and Access | Registration, authentication and account recovery. |
| Commercial | Products, services, pricing and offers. |
| General | Requests without a matching classification. |

## Classification Workflow

1. Receive the customer request.
2. Normalize and validate the message.
3. Identify relevant keywords.
4. Calculate category scores.
5. Identify the highest-scoring categories.
6. Resolve ambiguities when necessary.
7. Route the request to the appropriate department.

## Architecture

SupportBot follows a modular architecture that separates message processing, classification, validation, and user interaction.

| Component | Responsibility |
|---|---|
| main.py | Application execution and user interaction. |
| classificador.py | Classification engine and category scoring. |
| categorias.py | Department definitions and classification keywords. |
| validador.py | Message validation. |
| tests/ | Automated verification of system behavior. |

## Technology Stack

- Python 3.14
- Pytest
- Git

## Engineering Principles

- Object-Oriented Programming
- Single Responsibility Principle
- Separation of Concerns
- Modular Architecture
- Defensive Programming
- Automated Testing

## Project Structure

```text
SupportBot/
├── main.py
├── classificador.py
├── categorias.py
├── validador.py
├── tests/
│   ├── test_classificador.py
│   └── test_validador.py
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

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

```bash
python main.py
```

## Automated Testing

Execute the test suite:

```bash
python -m pytest -v
```

### Test Results

| Component | Total | Passed | Failed |
|---|---:|---:|---:|
| Classification Engine | 10 | 10 | 0 |
| Message Validator | 8 | 8 | 0 |
| Total | 18 | 18 | 0 |

Current test pass rate: 100%.

### Tested Scenarios

- Individual category classification.
- Multiple matching categories.
- Score-based category selection.
- Ambiguous requests.
- Unclassified messages.
- Repeated keywords.
- Empty messages.
- Invalid message content.

## Current Limitations

The deterministic classification engine relies on predefined keywords and substring matching.

Consequently, classification accuracy may be affected by synonyms, spelling variations, contextual ambiguity, and partial keyword matches.

The current interface operates through the command line. Department routing is represented by classification results rather than integration with external ticket management platforms.

## Development Roadmap

### Phase 1 — Core Classification Engine

- [x] Interactive command-line interface
- [x] Message normalization
- [x] Message validation
- [x] Keyword-based classification

### Phase 2 — Architecture and Reliability

- [x] Modular architecture
- [x] Object-oriented classification engine
- [x] Score-based classification
- [x] Ambiguity detection and resolution
- [x] Input validation
- [x] Exception handling
- [x] Automated unit testing

### Phase 3 — AI Integration

- [ ] Large Language Model integration
- [ ] HTTP and JSON communication
- [ ] Prompt engineering
- [ ] Structured output validation
- [ ] Classification strategy abstraction
- [ ] Deterministic fallback mechanism
- [ ] Secure API credential management
- [ ] Integration testing

### Phase 4 — Performance Evaluation and Security

- [ ] Labeled evaluation dataset
- [ ] Classification accuracy metrics
- [ ] Comparative classifier evaluation
- [ ] Error analysis
- [ ] Latency analysis
- [ ] Operational cost analysis
- [ ] Prompt injection testing
- [ ] Reliability and security validation

## Project Status

Under active development.

The deterministic classification engine is implemented and its current unit test suite is passing. AI-powered classification and comparative performance evaluation are planned for subsequent releases.

## Author

**Rodrigo Andrade**

Software Engineering | Software Development | Artificial Intelligence

GitHub: [RodrigoAndradeDev](https://github.com/RodrigoAndradeDev)
