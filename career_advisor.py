"""Career advisor: what to improve in your resume for a specific job."""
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
    temperature=0.7,  # exercise: try 0.5 or 0.2 for more focused, repeatable advice
    max_tokens=1024,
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



# Function to generate career advice
def generate_career_advice(position_applied, job_description, resume_content):
    if not resume_content or not resume_content.strip():
        return "Please paste your resume content first."

    prompt = (
        f"Considering the job description: {job_description}, and the resume provided: {resume_content}, "
        "identify areas for enhancement in the resume. Offer specific suggestions on how to improve these "
        "aspects to better match the job requirements and increase the likelihood of being selected for "
        f"the position of {position_applied}."
    )
    return ask(prompt)


# Create Gradio interface for the career advice application
career_advice_app = gr.Interface(
    fn=generate_career_advice,
    flagging_mode="never",
    inputs=[
        gr.Textbox(label="Position Applied For", placeholder="Enter the position you are applying for..."),
        gr.Textbox(label="Job Description Information", placeholder="Paste the job description here...", lines=10),
        gr.Textbox(label="Your Resume Content", placeholder="Paste your resume content here...", lines=10),
    ],
    outputs=gr.Textbox(label="Advice"),
    title="Career Advisor",
    description="Enter the position you're applying for, paste the job description, and your resume "
                "content to get advice on what to improve for getting this job.",
)

# Launch the application
career_advice_app.launch(server_name="0.0.0.0", server_port=7860)
