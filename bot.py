import json
import discord
from discord.ext import commands

def hex_to_int(hex_color: str) -> int:
    hex_color = hex_color.strip().lstrip("#")
    return int(hex_color, 16)

def build_embed(section: dict) -> discord.Embed:
    embed = discord.Embed(
        title=section.get("title", "Payment Details"),
        description=section.get("description", None),
        color=hex_to_int(section.get("color_hex", "#2B2D31"))
    )

    # Add detail fields
    for field in section.get("details", []):
        embed.add_field(
            name=str(field.get("name", "Info")),
            value=str(field.get("value", "—")),
            inline=bool(field.get("inline", False))
        )

    # Thumbnail logo
    logo_url = section.get("logo_url")
    if logo_url:
        embed.set_thumbnail(url=logo_url)

    # Footer
    footer = section.get("footer")
    if footer:
        embed.set_footer(text=footer)

    return embed

# Load config
with open("config.json", "r", encoding="utf-8") as f:
    CONFIG = json.load(f)

import os
TOKEN = os.getenv("TOKEN")


intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"✅ Logged in as {bot.user} | Synced {len(synced)} commands")
    except Exception as e:
        print(f"⚠️ Failed to sync commands: {e}")

# Toggle this:
# - True  = only the person who ran the command can see it (private)
# - False = everyone in the channel can see it (public)
PUBLIC_MESSAGES = True
OWNER_ID = 1410760684920246352


@bot.tree.command(name="paypal", description="Show PayPal payment details")
async def paypal(interaction: discord.Interaction):
    embed = build_embed(CONFIG["paypal"])
    await interaction.response.send_message(embed=embed, ephemeral=not PUBLIC_MESSAGES)

@bot.tree.command(name="banktransfer", description="Show bank transfer details")
async def banktransfer(interaction: discord.Interaction):
    embed = build_embed(CONFIG["banktransfer"])
    await interaction.response.send_message(embed=embed, ephemeral=not PUBLIC_MESSAGES)

@bot.tree.command(name="applepay", description="Show Apple Pay details")
async def applepay(interaction: discord.Interaction):
    embed = build_embed(CONFIG["applepay"])
    await interaction.response.send_message(embed=embed, ephemeral=not PUBLIC_MESSAGES)

bot.run(TOKEN)
