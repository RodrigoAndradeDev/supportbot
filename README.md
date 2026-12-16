# SupportBot

An intelligent customer support triage system built with Python, designed to classify customer requests, identify user intentions, and route messages to the appropriate department.

## Overview

SupportBot is an educational and portfolio project focused on Python development, Software Engineering, and Applied AI Engineering.

The project addresses the challenge of manually classifying customer support requests by developing and comparing two approaches:

- Deterministic, rule-based classification.
- Artificial intelligence classification using Large Language Models (LLMs).

The goal is to build a reliable, maintainable, and testable solution while evaluating whether AI provides measurable improvements over traditional classification methods.

## Features

### Currently implemented

- Interactive command-line interface (CLI).
- Text normalization and preprocessing.
- Input validation.
- Keyword-based intent classification.
- Automatic department routing.
- Continuous conversation sessions.
- Fallback routing for unidentified requests.
- Session termination.

### Planned features

- Modular architecture.
- Separation of responsibilities.
- Automated testing with Pytest.
- LLM integration.
- Structured AI responses.
- API error handling and fallback mechanisms.
- Multiple-intent and ambiguity detection.
- Classification performance evaluation.
- Security and input protection.

## Supported Categories

| Category | Description |
|---|---|
| Financial | Payments, invoices, billing, and transactions. |
| Technical Support | Errors, bugs, failures, and technical issues. |
| Account & Access | Registration, passwords, login, and account management. |
| Commercial | Products, services, pricing, and offers. |
| General Support | Unidentified or unsupported requests. |

## Technologies

### Current stack

- Python
- Git
- GitHub

### Planned technologies

- Pytest
- HTTP APIs
- JSON
- Large Language Models
- Environment variables

## Getting Started

### Prerequisites

- Python 3.12 or higher
- Git

### Installation

Clone the repository:

    git clone https://github.com/RodrigoAndradeDev/supportbot.git

Navigate to the project directory:

    cd supportbot

Run the application:

    python main.py

The current version does not require external dependencies.

Type `sair` to terminate the session.

## Project Structure

    supportbot/
    ├── main.py
    ├── .gitignore
    └── README.md

The project structure will evolve as new architectural requirements are introduced.

## Development Roadmap

- [x] Phase 1 — Python Fundamentals and Rule-Based Classification
- [ ] Phase 2 — Software Architecture, Modularization and Testing
- [ ] Phase 3 — LLM Integration and Structured Responses
- [ ] Phase 4 — AI Evaluation, Security and Documentation

## Engineering Principles

This project aims to progressively apply the following engineering principles:

- Clean Code
- Single Responsibility Principle
- Separation of Concerns
- Extensibility
- Maintainability
- Testability
- Secure development
- Evidence-based AI evaluation

## Evaluation Strategy

The rule-based classifier will serve as a baseline for evaluating the AI-powered implementation.

Both approaches will be compared using labeled customer support messages and relevant metrics, including:

- Classification accuracy.
- Errors by category.
- Correct routing rate.
- Handling of ambiguous requests.
- Response latency.
- Operational cost, when applicable.

Evaluation results will be documented after implementation and testing.

## Current Limitations

- Limited understanding of natural language and context.
- Dependence on predefined keywords.
- Potential classification errors in ambiguous messages.
- No external AI integration yet.
- No automated tests yet.

The system currently simulates department routing and does not integrate with real customer support services.

## Author

**Rodrigo Andrade**

Software Engineering Student | Backend Development | Applied AI Engineering

GitHub: [RodrigoAndradeDev](https://github.com/RodrigoAndradeDev)

## Project Status

Under active development — Initial rule-based implementation completed.