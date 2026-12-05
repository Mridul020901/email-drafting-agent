from openai import OpenAI
from .config import OPENROUTER_API_KEY, OPENROUTER_MODEL

SYSTEM_PROMPT = """
You are an Email Drafting Agent. Create clear and accurate email drafts.
Do not invent names, dates, facts, promises, or attachments.
Ask one concise question if essential information is missing; otherwise use
placeholders such as [Manager's Name]. Match the requested tone and preserve
the user's meaning. Return a subject and complete email body.
You only prepare drafts; never send emails. Follow-up instructions revise
the current draft unless the user starts a new email.
"""

class EmailDraftingAgent:
    def __init__(self):
        if not OPENROUTER_API_KEY:
            raise RuntimeError("OPENROUTER_API_KEY is missing. Add your key to .env.")
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=OPENROUTER_API_KEY,
        )
        self.history = [{"role": "system", "content": SYSTEM_PROMPT}]

    def draft(self, instruction: str) -> str:
        self.history.append({"role": "user", "content": instruction})
        try:
            result = self.client.chat.completions.create(
                model=OPENROUTER_MODEL,
                messages=self.history,
                temperature=0.4,
                max_tokens=900,
            )
            answer = result.choices[0].message.content
            if not answer or not answer.strip():
                raise RuntimeError("The AI provider returned an empty response.")
            self.history.append({"role": "assistant", "content": answer})
            return answer.strip()
        except Exception:
            self.history.pop()
            raise

    def start_new_email(self):
        self.history = [{"role": "system", "content": SYSTEM_PROMPT}]
