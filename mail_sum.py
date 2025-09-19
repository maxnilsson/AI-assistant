import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def summarize_emails(emails):
    """
    Tar en lista med mejl (dicts med from, subject, received) och returnerar en GPT-sammanfattning.
    """
    if not emails:
        return "Inga mejl att sammanfatta."

    text = "Här är de senaste mejlen:\n\n"
    for m in emails:
        text += f"- Från: {m['from']}, Ämne: {m['subject']}, Mottaget: {m['received']}\n"

    prompt = f"""
Sammanfatta de här mejlen kortfattat på svenska i punktform.
{text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Du är en assistent som sammanfattar inkommande mejl."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=300
    )

    return response.choices[0].message.content.strip()
