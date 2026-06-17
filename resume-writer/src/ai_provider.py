import os
import openai
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")

if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY


def modify_text(original_text, job_description='', job_title='', company=''):
    """Call OpenAI to produce a keyword-injected resume text preserving formatting and length.
    Returns modified text or None on failure.
    """
    if not OPENAI_API_KEY:
        return None

    prompt = (
        "You are a resume editor. Given the original resume text delimited by <<<RESUME>>> "
        "and a job description delimited by <<<JD>>>, produce a modified resume that:\n"
        "- preserves formatting and line breaks\n"
        "- keeps overall length within ±5% of the original (prefer same number of pages)\n"
        "- injects relevant keywords from the job description naturally into bullets or summary\n"
        "- do not invent employment dates, companies, or responsibilities that are untrue; only rephrase or add keyword-focused bullets based on existing content\n"
        "Output only the modified resume text and preserve existing bullet markers.\n\n"
        "<<<JD>>>\n" + (job_description or "") + "\n<<<RESUME>>>\n" + (original_text or "")
    )

    try:
        resp = openai.ChatCompletion.create(
            model=OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are a helpful resume editor."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
            max_tokens=1500,
        )
        return resp["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print("OpenAI error:", e)
        return None
