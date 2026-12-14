@'
# Resume Application Tracking System (ATS) Using Google Gemini Pro

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.40%2B-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google GenAI](https://img.shields.io/badge/Google%20GenAI%20SDK-Gemini-4285F4?logo=google&logoColor=white)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An AI-powered **Resume Application Tracking System (ATS) & Career Readiness Web Application** built with **Streamlit**, the **Google GenAI SDK (`google-genai`)**, **PyMuPDF (`pymupdf`)**, and **Pillow**. It evaluates a candidate's PDF resume against a target job description across four dedicated workflows: **HR Evaluation**, **ATS Match Score**, **Skill Improvements**, and **AI Mock Interviewer**.

---

## Table of Contents
- [Overview](#overview)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Application Screenshots](#application-screenshots)
- [Sample Evaluation Outputs](#sample-evaluation-outputs)
- [Project Structure](#project-structure)
- [Local Setup & Installation](#local-setup--installation)
- [API Key Configuration & Security](#api-key-configuration--security)
- [License](#license)

---

## Overview

Modern hiring pipelines evaluate candidates on semantic alignment, role-specific impact, and domain keyword coverage rather than basic string matching alone. This application renders the first page of an uploaded PDF resume as a high-resolution JPEG image in memory using **PyMuPDF** and passes both visual layout context and job description text into **Google Gemini** for structured, multi-perspective career feedback.

---

## Key Features

- **HR Evaluation:** Provides a hiring-manager-style assessment covering overall candidate-to-role fit, core technical strengths, potential gaps, and interview focus areas.
- **ATS Match Score:** Estimates a percentage compatibility score, identifies missing high-impact keywords, and suggests targeted bullet-point improvements.
- **Skill Improvements:** Generates an actionable upskilling roadmap covering tools, certifications, and portfolio additions tailored to the target role.
- **AI Mock Interviewer:** Produces customized technical and behavioral interview questions grounded in the candidate's actual projects and the job description.
- **In-Memory PDF-to-Image Pipeline:** Converts uploaded PDF resumes into JPEG byte streams via `pymupdf` (`fitz`) and `Pillow` without writing temporary user files to disk.

---

## System Architecture

```text
┌─────────────────────────┐
│  Target Job Description │──┐
└─────────────────────────┘  │    ┌────────────────────────────────────┐    ┌──────────────────────────┐
                             ├───▶│  google-genai Client               │───▶│  Streamlit Multi-Tab UI  │
┌─────────────────────────┐  │    │  • Multimodal Image + Text Prompt  │    │  • HR Evaluation         │
│  Resume PDF (Page 1)    │──┘    │  • Exponential Backoff Retry Logic │    │  • ATS Match Score       │
│  PyMuPDF -> JPEG Bytes  │       └────────────────────────────────────┘    │  • Skill Roadmap         │
└─────────────────────────┘                                                 │  • AI Mock Interviewer   │
                                                                            └──────────────────────────┘