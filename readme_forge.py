from pathlib import Path
from dotenv import dotenv_values
from openai import OpenAI

# --- 1) Load API key with smart fallback ---
# Local .env (override)
PROJECT_ENV = Path(__file__).parent / ".env"
# Master .env in ai_freedom folder (one level up)
MASTER_ENV = Path(__file__).parent.parent / ".env"

def load_api_key() -> str:
    key = ""
    if PROJECT_ENV.exists():
        key = dotenv_values(PROJECT_ENV).get("OPENAI_API_KEY", "").strip()
    elif MASTER_ENV.exists():
        key = dotenv_values(MASTER_ENV).get("OPENAI_API_KEY", "").strip()
    return key

api_key = load_api_key()
assert api_key.startswith("sk-"), "OPENAI_API_KEY missing/invalid. Put it in a local .env or ai_freedom/.env"

client = OpenAI(api_key=api_key)

# --- 2) Prompt template for a pro README ---
TEMPLATE_HINT = """You are a world-class README writer.
Write a clean, skimmable, production-quality README.md for the project below.

Rules:
- Start with an H1 title using the project name.
- One-line value prop tagline under the title.
- Sections: Features, Quickstart, Usage Examples, Configuration, Roadmap, FAQ, License.
- Include code blocks for install & run commands.
- Keep it concise but professional; no filler.
"""

def forge_readme(name: str, purpose: str) -> str:
    prompt = f"""Project name: {name}
Purpose / what it does: {purpose}
Target user: solo builder learning fast
Output: a single README.md in Markdown following the rules."""
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": TEMPLATE_HINT},
            {"role": "user", "content": prompt}
        ],
        temperature=0.5,
        max_tokens=900
    )
    return resp.choices[0].message.content

if __name__ == "__main__":
    print("\n🔧 README Forge")
    project_name = input("Project name: ").strip()
    purpose = input("One sentence on what it does / why: ").strip()

    md = forge_readme(project_name, purpose)
    Path("README.md").write_text(md, encoding="utf-8")
    print("\n✅ Generated README.md in this folder")
