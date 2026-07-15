# AI-Powered Debugging & Refactoring of a Legacy Python Data Processing System

## Project Overview

This project demonstrates a real-world software maintenance workflow by analysing, debugging, testing, refactoring, and documenting a legacy Python application.

The original application processes customer and transaction data, generates analytical reports, and exports processed data. During execution, the export process failed with an intermittent runtime error and performance issues.

The objective was to investigate the problem using AI-assisted development techniques, reproduce the bug with automated testing, implement a reliable fix, improve performance, and document the complete debugging process.

---

## Project Objectives

- Understand an unfamiliar legacy codebase
- Diagnose production failures using log analysis
- Identify the root cause of the bug
- Create automated unit tests to reproduce the issue
- Refactor inefficient code
- Improve performance and maintainability
- Document the debugging workflow

---

## Technologies Used

- Python 3
- unittest
- CSV Processing
- JSON Processing
- Logging
- AI-Assisted Debugging
- Software Refactoring
- Git & GitHub

---

## Project Structure

```
.
├── process_data.py          # Main application
├── test_process_data.py     # Unit tests
├── error.log                # Production error log
├── DEBUG_LOG.md             # Debugging documentation
├── customers.csv
├── transactions.csv
└── README.md
```

---

## Debugging Workflow

### Step 1 — Code Analysis

- Analysed the legacy codebase
- Understood the responsibilities of each function
- Identified complex and inefficient areas

---

### Step 2 — Root Cause Analysis

Using the provided production logs, the export process failed with:

```
'dict' object has no attribute 'keys'
```

The investigation revealed that the export function assumed all customer records had a consistent dictionary structure during CSV generation.

---

### Step 3 — Bug Reproduction

A dedicated unit test was created using Python's **unittest** framework.

The test intentionally recreated the same failure observed in production to verify the issue before applying any fixes.

---

### Step 4 — Refactoring

The problematic export function was improved by:

- improving defensive error handling
- validating customer data before export
- simplifying the export logic
- improving readability
- reducing unnecessary processing
- making the implementation easier to maintain

---

### Step 5 — Validation

After refactoring:

- All unit tests passed
- Export completed successfully
- Reports generated correctly
- Application stability improved

---

## Skills Demonstrated

- Python Development
- Debugging Production Issues
- Log Analysis
- Unit Testing
- Code Refactoring
- Performance Optimization
- Defensive Programming
- Software Documentation
- AI-Assisted Development
- Problem Solving

---

## Learning Outcomes

This project strengthened my understanding of:

- Debugging legacy applications
- Writing reproducible unit tests
- Identifying root causes using production logs
- Refactoring code without changing functionality
- Applying software engineering best practices
- Using AI tools effectively during software maintenance

---

## Author

**Rathina Rajan**

Graduate Mechanical Engineer transitioning into Software Development and RPA.

Currently building projects in:

- Python
- UiPath Automation
- Git & GitHub
- Software Testing
- AI-Assisted Development

---
