import discord
from discord.ext import commands
import re

TOKEN = "MTQ2OTQ1OTc0NDc4MjgxMTIyOA.G5Fm9z.ZkcB8MZAEHjMJG1kGiOLFbpetvJOsT8ww0cyy4"

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# ----- Simple AI-like keyword models -----

SEXUAL_WORDS = ["sex", "nude", "xxx", "18+", "hot", "nsfw"]
ABUSE_WORDS = ["fuck", "bitch", "hate", "kill", "idiot"]
DRUG_WORDS = ["weed", "cocaine", "drug", "smoke"]

def analyze_text(text):
    text = text.lower()
    result = []

    sexual_hits = [w for w in SEXUAL_WORDS if w in text]
    abuse_hits = [w for w in ABUSE_WORDS if w in text]
    drug_hits = [w for w in DRUG_WORDS if w in text]

    if sexual_hits:
        result.append({
            "type": "Sexual Content",
            "confidence": 80 + len(sexual_hits)*3,
            "reason": f"Explicit/suggestive words detected: {', '.join(sexual_hits)}"
        })

    if abuse_hits:
        result.append({
            "type": "Harassment / Abuse",
            "confidence": 65 + len(abuse_hits)*3,
            "reason": f"Abusive language detected: {', '.join(abuse_hits)}"
        })

    if drug_hits:
        result.append({
            "type": "Drugs / Illegal Activity",
            "confidence": 70 + len(drug_hits)*3,
            "reason": f"Drug-related terms detected: {', '.join(drug_hits)}"
        })

    return result


@bot.event
async def on_ready():
    print(f"Bot logged in as {bot.user}")

@bot.command()
@commands.has_role("Moderator")  # private server protection
async def check(ctx, *, input_value):
    # Fake placeholder text (real scraping later)
    fake_caption = input_value

    analysis = analyze_text(fake_caption)

    if not analysis:
        await ctx.send(
            "🟢 **Low Risk**\n"
            "Koi clear violation detect nahi hui.\n"
            "Final decision Instagram ka hota hai."
        )
        return

    message = "**📌 AI Violation Analysis Report**\n\n"
    for i, item in enumerate(analysis, start=1):
        message += (
            f"**{i️⃣} {item['type']}**\n"
            f"Confidence: {item['confidence']}%\n"
            f"Reason: {item['reason']}\n\n"
        )

    message += "⚠️ *Final decision Instagram ka hota hai*"
    await ctx.send(message)

bot.run(TOKEN)