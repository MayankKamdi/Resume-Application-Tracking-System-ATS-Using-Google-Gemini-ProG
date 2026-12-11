import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
import pymupdf  # Modern PyMuPDF
import io
import os
import time
from dotenv import load_dotenv

load_dotenv()

# Setup Streamlit app configuration
st.set_page_config(
    page_title="Resume Application Tracking System (ATS) Using Google Gemini Pro",
    page_icon="",
    layout="wide"
)

# Custom modern styling & animations
st.markdown("""
    <style>
        .main-title {
            background: linear-gradient(90deg, #4F46E5 0%, #3B82F6 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-size: 2.8em;
            font-weight: 800;
            text-align: center;
            margin-bottom: 10px;
        }
        .tagline {
            text-align: center;
            color: #64748B;
            font-size: 1.2em;
            margin-bottom: 30px;
        }
        .stButton button {
            background: linear-gradient(135deg, #4F46E5 0%, #3B82F6 100%);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 10px 24px;
            font-weight: 600;
            width: 100%;
            transition: all 0.3s ease;
        }
        .stButton button:hover {
            opacity: 0.9;
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
        }
    </style>
""", unsafe_allow_html=True)

# Sidebar for API Key & Configuration
with st.sidebar:
    st.markdown("###  Configuration & Setup")
    api_key_input = st.text_input(
        " Enter Google Gemini API Key:", 
        type="password", 
        value=os.getenv("GEMINI_API_KEY", ""), 
        help="Paste your valid Google Gemini API key here"
    )
    
    if api_key_input:
        st.success("API Key active & configured!")
    else:
        st.warning("Please paste a valid Google Gemini API key to proceed.")
    
    st.markdown("---")
    st.markdown("###  Quick Tips")
    st.markdown("- Upload clear, text-selectable PDF resumes.")
    st.markdown("- Paste the complete job description for accurate ATS keyword matching.")

def get_gemini_response(input_text, image_bytes, prompt, api_key):
    """Generates content using the official google-genai Client and gemini-3.8-flash with retry logic."""
    if not api_key:
        raise ValueError("Gemini API key is missing. Please enter it in the sidebar.")
    
    client = genai.Client(api_key=api_key)
    
    image_part = types.Part.from_bytes(
        data=image_bytes,
        mime_type="image/jpeg",
    )
    
    contents = [input_text, image_part, prompt]
        
    max_retries = 3
    delay = 2
    for attempt in range(max_retries):
        try:
            response = client.models.generate_content(
                model='gemini-3.8-flash',
                contents=contents
            )
            return response.text
        except Exception as e:
            if "503" in str(e) or "UNAVAILABLE" in str(e):
                if attempt < max_retries - 1:
                    time.sleep(delay)
                    delay *= 2
                    continue
            raise e

def convert_pdf_to_bytes(uploaded_file):
    """Converts the first page of an uploaded PDF into JPEG bytes."""
    pdf_document = pymupdf.open(stream=uploaded_file.read(), filetype="pdf")
    page = pdf_document.load_page(0)  # Load the first page
    pix = page.get_pixmap()
    
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='JPEG')
    return img_byte_arr.getvalue()

# Main Header
st.markdown('<h1 class="main-title"> Resume Application Tracking System (ATS) Using Google Gemini Pro </h1>', unsafe_allow_html=True)
st.markdown('<p class="tagline">Powered by Google Gemini • Smart Matchmaking, Skill Improvement & Mock Interviewer</p>', unsafe_allow_html=True)

# Layout columns for inputs
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("###  1. Job Description")
    input_text = st.text_area("Paste the target job description here...", height=220, key="input_desc")

with col2:
    st.markdown("###  2. Candidate Resume")
    uploaded_file = st.file_uploader("Upload resume PDF document", type="pdf", key="resume_file")
    if uploaded_file is not None:
        st.success(" Resume loaded and parsed successfully!")

# Prompts setup
input_prompt1 = """
You are an experienced Technical Human Resource Manager. Review the provided resume against the job description.
Share your professional evaluation on whether the candidate's profile aligns with the role. 
Highlight the core strengths and potential weaknesses of the applicant clearly with professional formatting.
"""

input_prompt2 = """
You are an elite career development coach. Review the provided resume and job description, 
and suggest practical, actionable steps the candidate can take to improve their skillset, certifications, and experience.
"""

input_prompt3 = """
You are a skilled ATS scanner. Evaluate the resume against the job description. 
First, provide a precise estimated percentage match score (e.g. Match: 85%). 
Then list the missing critical keywords, and finally, give your definitive summary thoughts.
"""

input_prompt4 = """
You are an expert technical interviewer. Based on the job description and candidate resume, 
generate 5 tailored mock interview questions with suggested talking points or ideal answers for the candidate.
"""

# Tabs for distinct, impressive features
if uploaded_file is not None and api_key_input:
    uploaded_file.seek(0)
    image_bytes = convert_pdf_to_bytes(uploaded_file)
    
    tab1, tab2, tab3, tab4 = st.tabs([
        " HR Evaluation", 
        " ATS Match Score", 
        " Skill Improvements", 
        " AI Mock Interviewer"
    ])
    
    with tab1:
        st.subheader("Professional HR Evaluation")
        if st.button("Generate HR Review", key="btn1"):
            with st.spinner("Analyzing resume against role requirements..."):
                try:
                    response = get_gemini_response(input_text, image_bytes, input_prompt1, api_key_input)
                    st.markdown(response)
                except Exception as e:
                    st.error(f"Error during generation: {e}")

    with tab2:
        st.subheader("ATS Compatibility & Keyword Gap")
        if st.button("Run ATS Match Analysis", key="btn2"):
            with st.spinner("Scanning for keywords and compatibility score..."):
                try:
                    response = get_gemini_response(input_text, image_bytes, input_prompt3, api_key_input)
                    st.markdown(response)
                except Exception as e:
                    st.error(f"Error during generation: {e}")

    with tab3:
        st.subheader("Skillset Upgrade Roadmap")
        if st.button("Generate Growth Plan", key="btn3"):
            with st.spinner("Building custom career trajectory roadmap..."):
                try:
                    response = get_gemini_response(input_text, image_bytes, input_prompt2, api_key_input)
                    st.markdown(response)
                except Exception as e:
                    st.error(f"Error during generation: {e}")

    with tab4:
        st.subheader(" AI Mock Interview & Questions Generator")
        st.markdown("Practice tailored interview questions curated precisely from your resume and the target job description.")
        if st.button("Generate Custom Mock Interview", key="btn4"):
            with st.spinner("Formulating personalized interview questions..."):
                try:
                    response = get_gemini_response(input_text, image_bytes, input_prompt4, api_key_input)
                    st.markdown(response)
                except Exception as e:
                    st.error(f"Error during generation: {e}")
else:
    if not api_key_input:
        st.warning(" Please enter your Google Gemini API key in the sidebar input box to unlock the application.")
    elif uploaded_file is None:
        st.info(" Please upload your resume PDF and enter the job description above to unlock the AI ATS and Interview Suite.")