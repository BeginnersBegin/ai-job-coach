"""Resume polisher: improve resume content for a target position."""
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
    max_tokens=512,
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



# Function to polish the resume using the model, making polish_prompt optional
def polish_resume(position_name, resume_content, polish_prompt=""):
    if not resume_content or not resume_content.strip():
        return "Please paste some resume content first."

    # Check if polish_prompt is provided and adjust the prompt accordingly
    if polish_prompt and polish_prompt.strip():
        prompt_use = (
            f"Given the resume content: '{resume_content}', polish it based on the following "
            f"instructions: {polish_prompt} for the {position_name} position."
        )
    else:
        prompt_use = (
            f"Suggest improvements for the following resume content: '{resume_content}' to better "
            f"align with the requirements and expectations of a {position_name} position. Return the "
            "polished version, highlighting necessary adjustments for clarity, relevance, and impact "
            "in relation to the targeted role."
        )
    return ask(prompt_use)


# Create Gradio interface for the resume polish application
resume_polish_application = gr.Interface(
    fn=polish_resume,
    flagging_mode="never",
    inputs=[
        gr.Textbox(label="Position Name", placeholder="Enter the name of the position..."),
        gr.Textbox(label="Resume Content", placeholder="Paste your resume content here...", lines=20),
        gr.Textbox(label="Polish Instruction (Optional)",
                   placeholder="Enter specific instructions or areas for improvement (optional)...", lines=2),
    ],
    outputs=gr.Textbox(label="Polished Content"),
    title="Resume Polish Application",
    description="This application helps you polish your resume. Enter the position you want to apply for, "
                "your resume content, and specific instructions or areas for improvement (optional), "
                "then get a polished version of your content.",
)

# Launch the application
resume_polish_application.launch(server_name="0.0.0.0", server_port=7860)
