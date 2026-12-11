@'
# Resume Application Tracking System (ATS) Using Google Gemini Pro

An AI-powered **Resume ATS & Career Readiness Web Application** built with **Streamlit**, the **Google GenAI SDK (`google-genai`)**, **PyMuPDF (`pymupdf`)**, and **Pillow**. Designed for modern job seekers and hiring workflows, it benchmarks a candidate's resume PDF against a target job description across four interactive modules: **HR Evaluation**, **ATS Match Score**, **Skill Improvements**, and **AI Mock Interviewer**.

## Overview

Modern applicant screening relies on semantic alignment, domain terminology, and role-specific evidence rather than basic word counts alone. This application renders the first page of an uploaded PDF resume as a high-resolution image via PyMuPDF and passes it alongside the target job description into Google Gemini for structured, multimodal evaluation.

## Core Capabilities

- **HR Evaluation:** Delivers a hiring-manager-style candidate fit assessment covering core strengths, potential gaps or inconsistencies, and targeted interview focus areas.
- **ATS Match Score:** Computes an estimated percentage match, surfaces missing high-impact keywords, and highlights resume refinements to improve screening alignment.
- **Skill Improvements:** Builds a practical upskilling, certification, and portfolio roadmap tailored to bridge gaps between current experience and role requirements.
- **AI Mock Interviewer:** Generates role- and resume-specific interview questions with strong talking points and structured answer angles.
- **Multimodal PDF Pipeline:** Converts uploaded resume PDFs into JPEG byte payloads in memory using PyMuPDF and Pillow for direct visual-plus-text reasoning.

## Architecture & Gemini Integration

```text
Job Description (Text) ──┐
                         ├──▶ google-genai Client ──▶ Streamlit Multi-Tab UI
Resume PDF (Page 1 JPEG) ┘     (with retry logic)      (HR / ATS / Skills / Interview)