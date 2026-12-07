"""Customized cover letter generator."""
import os

import gradio as gr

from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.foundation_models.schema import TextChatParameters

# --- watsonx settings ---------------------------------------------------------
# In the IBM Skills Network Cloud IDE no API key is needed ("skills-network").
# Anywhere else, set WATSONX_APIKEY and WATSONX_PROJECT_ID (see README).
API_KEY = os.getenv("WATSONX_APIKEY", "")
project_id = os.getenv("WATSONX_PROJECT_ID", "skills-network")
WATSONX_URL = os.getenv("WATSONX_URL", "https://us-south.ml.cloud.ibm.com")
model_id = os.getenv("WATSONX_MODEL_ID", "meta-llama/llama-4-maverick-17b-128e-instruct-fp8")

credentials = Credentials(url=WATSONX_URL, api_key=API_KEY) if API_KEY else Credentials(url=WATSONX_URL)


# Generation parameters
params = TextChatParameters(
    temperature=0.7,
    max_tokens=1024,  # a full letter needs more than 512 tokens
)

# Initialize the model
model = ModelInference(
    model_id=model_id,
    credentials=credentials,
    project_id=project_id,
    params=params,
)


def ask(prompt_txt):
    """Send one user message to the model and return the reply text."""
    messages = [{"role": "user", "content": [{"type": "text", "text": prompt_txt}]}]
    generated_response = model.chat(messages=messages)
    return generated_response["choices"][0]["message"]["content"]


# Exercise: set USE_SKILL_KEYWORDS = True to type skill keywords instead of a full job description
USE_SKILL_KEYWORDS = False


# Function to generate a customized cover letter
def generate_cover_letter(company_name, position_name, job_description, resume_content):
    if not resume_content or not resume_content.strip():
        return "Please paste your resume content first."

    job_info = (f"the required job skills: {job_description}" if USE_SKILL_KEYWORDS
                else f"the job description: {job_description}")
    prompt = (
        f"Generate a customized cover letter using the company name: {company_name}, the position "
        f"applied for: {position_name}, and {job_info}. Ensure the cover letter highlights my "
        f"qualifications and experience as detailed in the resume content: {resume_content}. Adapt the "
        "content carefully to avoid including experiences not present in my resume but mentioned in "
        "the job description. The goal is to emphasize the alignment between my existing skills and "
        "the requirements of the role."
    )
    return ask(prompt)


job_input = (
    gr.Textbox(label="Job Skills Keywords", placeholder="Paste the job required skills keywords here...", lines=2)
    if USE_SKILL_KEYWORDS else
    gr.Textbox(label="Job Description Information", placeholder="Paste the job description here...", lines=10)
)

# Create Gradio interface for the cover letter generation application
cover_letter_app = gr.Interface(
    fn=generate_cover_letter,
    flagging_mode="never",
    inputs=[
        gr.Textbox(label="Company Name", placeholder="Enter the name of the company..."),
        gr.Textbox(label="Position Name", placeholder="Enter the name of the position..."),
        job_input,
        gr.Textbox(label="Resume Content", placeholder="Paste your resume content here...", lines=10),
    ],
    outputs=gr.Textbox(label="Customized Cover Letter"),
    title="Customized Cover Letter Generator",
    description="Generate a customized cover letter by entering the company name, position name, "
                "job description and your resume.",
)

# Launch the application
cover_letter_app.launch(server_name="0.0.0.0", server_port=7860)
