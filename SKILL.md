
---
name: smartquizzer
description: An AI-powered adaptive quiz generator that creates multiple-choice questions from uploaded study materials using Python, Streamlit, and OpenAI.
---

# SmartQuizzer

## Overview

SmartQuizzer is an AI-based adaptive quiz generation application developed using Python and Streamlit.

It helps students evaluate their knowledge by generating multiple-choice questions from uploaded study materials.

## Features

- Upload study materials in PDF and TXT formats.
- Generate MCQs from uploaded content using AI.
- Select Easy, Medium, and Hard difficulty levels.
- Enter user details such as name and email.
- Complete quizzes using an overall 30-minute countdown.
- Automatically submit unanswered questions when the timer expires.
- Calculate quiz scores.
- Display performance analysis.
- Provide AI-generated answer explanations.
- Award achievement badges.

## Technology Stack

- Python
- Streamlit
- OpenAI API
- PyPDF2
- python-docx
- Pandas
- Plotly
- Python-dotenv

## Project Structure

- app.py: Main Streamlit application.
- requirements.txt: Required Python packages.
- README.md: Project documentation.
- .gitignore: Files excluded from Git tracking.
- SKILL.md: Instructions for AI agents.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## API Configuration

Configure the OpenAI API key through an environment variable.

Example:

```text
OPENAI_API_KEY=your_openai_api_key
```

Never expose API keys, passwords, or secret credentials.

## Run the Application

Start the application using:

```bash
python -m streamlit run app.py
```

## Application Workflow

1. Launch the SmartQuizzer application.
2. Enter user details.
3. Upload study material.
4. Select the preferred difficulty level.
5. Generate quiz questions.
6. Answer the multiple-choice questions.
7. Track the overall quiz countdown.
8. Submit the quiz or allow automatic submission when time expires.
9. View the final score and performance analysis.

## AI Agent Instructions

When working with SmartQuizzer:

- Follow the existing project structure.
- Preserve existing application functionality.
- Do not expose API credentials.
- Maintain the quiz timer and scoring logic.
- Avoid unnecessary changes to the application.
- Use the existing dependencies wherever possible.
