"""watsonx chatbot with a Gradio web page."""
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
    temperature=0.1,
    max_tokens=512,  # exercise answer: 256 cut answers off, 512 lets the model finish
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



# Function to generate a response from the model
def generate_response(prompt_txt):
    if not prompt_txt or not prompt_txt.strip():
        return "Please type a question first."
    return ask(prompt_txt)


# Create Gradio interface
chat_application = gr.Interface(
    fn=generate_response,
    flagging_mode="never",
    inputs=gr.Textbox(label="Input", lines=2, placeholder="Type your question here..."),
    outputs=gr.Textbox(label="Output"),
    title="Watsonx.ai Chatbot",
    description="Ask any question and the chatbot will try to answer.",
)

# Launch the app
chat_application.launch(server_name="0.0.0.0", server_port=7860)
