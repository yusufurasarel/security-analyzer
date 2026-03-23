# Security Analyzer V2

## Overview
A simple security tool that analyzes user input to detect potential vulnerabilities such as SQL injection and script injection.  
The system combines keyword-based detection with regex-based pattern matching and logs all results.

## Features
- Keyword detection (e.g., SELECT, DROP)
- Regex-based detection (SQL patterns, script tags)
- Logging system (log.txt)
- Modular structure (main, analyzer, logger)

## Architecture
User Input → Analyzer → Detection → Output → Logging

## Pseudocode
(you added this section)

## How to Run
```bash
python main.py