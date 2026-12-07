# AI Job Application Coach (watsonx.ai + Gradio)

Three LLM tools for job seekers, each a small web app:

- **Resume polisher:** rewrites resume content for a target position, with optional instructions.
- **Cover letter generator:** a tailored letter from the company, role, job description and your resume.
- **Career advisor:** compares your resume with a job description and says what to improve.

All three use **Llama 4 Maverick** on IBM **watsonx.ai** and a **Gradio** interface.

| File | What it is |
|---|---|
| `gradio_demo.py` | Gradio warm-up: add two numbers |
| `combine_demo.py` | Gradio exercise: join two sentences |
| `simple_llm.py` | Asks watsonx one question and prints the answer |
| `llm_chat.py` | watsonx chatbot web page |
| `resume_polisher.py` | Resume polisher |
| `cover_letter.py` | Cover letter generator |
| `career_advisor.py` | Career advisor |

Every script stands on its own and opens on port **7860**.

## Run in the IBM Skills Network Cloud IDE

```bash
pip install virtualenv
virtualenv my_env
source my_env/bin/activate
python3.11 -m pip install -r requirements.txt

python3.11 resume_polisher.py      # or any other script
```
Open **Launch Application → port 7860**. Press **Ctrl+C** before starting the next app.
If the port is still busy, run `fuser -k 7860/tcp`.

No API key is needed in the lab, because the scripts default to the `skills-network` project.

## Run on your own PC

Get an IBM Cloud API key (https://cloud.ibm.com/iam/apikeys) and a watsonx.ai
project ID. Associate the **watsonx.ai Runtime / Watson Machine Learning**
service with the project under *Manage → Services & integrations*. Then set the
key and ID as environment variables. Don't paste them into the code.

```bash
# Git Bash / Linux / macOS
export WATSONX_APIKEY="your-api-key"
export WATSONX_PROJECT_ID="your-project-id"
python resume_polisher.py
```
```powershell
# PowerShell
$env:WATSONX_APIKEY="your-api-key"; $env:WATSONX_PROJECT_ID="your-project-id"
python resume_polisher.py
```
Open http://127.0.0.1:7860. If your watsonx instance isn't in Dallas, also set
`WATSONX_URL` (e.g. `https://eu-de.ml.cloud.ibm.com`). To use a different model,
set `WATSONX_MODEL_ID`.

## Example input (resume polisher)

- **Position:** Machine Learning Engineer
- **Resume content:** *Designed and implemented a machine learning system that predicts hardware malfunction with more than 80% accuracy.*
- **Instructions:** *I used a random forest model, so make it more specific and eye-catching. Also mention the result: 20% cost savings.*

## Lab exercises (included)

| Exercise | Where |
|---|---|
| Combine two sentences | `combine_demo.py` |
| Fix cut-off chatbot answers | `llm_chat.py` uses `max_tokens=512` |
| Write your own polish prompt | `prompt_use` in `resume_polisher.py` |
| Skill keywords instead of a job description | Set `USE_SKILL_KEYWORDS = True` in `cover_letter.py` |
| Change `temperature` | `params` in `career_advisor.py` (try 0.5 or 0.2) |

## Changes from the lab code

- **Credentials:** read from environment variables, so one copy of the code works in the
  lab and locally, and keys never end up on GitHub.
- **Server address:** every app launches on `0.0.0.0:7860`, as the lab's Gradio demo does.
- **Empty inputs:** a blank resume or question gets a short message instead of an
  empty call to the model.
- **Cover letter length:** `max_tokens` is 1024 instead of 512, so letters aren't
  cut off halfway.
- **Unused imports removed:** `APIClient`, `Model` and `GenTextParamsMetaNames`. `Model` is deprecated.

## Credits

Built while completing the IBM Skills Network guided project
*"Your Personalized Job Application Coach Based on LLM"* (Hailey Quach, Ricky Shi).
