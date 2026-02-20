import discord
from discord.ext import commands, tasks
import os
from dotenv import load_dotenv
import datetime
from summarizer import get_trending_repos, summarize_repos

# Load environment variables
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
DAILY_CHANNEL_ID = os.getenv('DAILY_UPDATE_CHANNEL_ID')

if not TOKEN:
    raise ValueError("DISCORD_TOKEN environment variable not set.")

# Initialize Bot with slash command support
intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} ({bot.user.id})')
    print('Syncing slash commands...')
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s).")
    except Exception as e:
        print(f"Failed to sync slash commands: {e}")
        
    print('------')
    if DAILY_CHANNEL_ID:
        if not daily_update.is_running():
            daily_update.start()
            print(f"Started daily update background task targeting channel {DAILY_CHANNEL_ID}")

@bot.tree.command(name="ping", description="Check if the bot is responsive.")
async def ping(interaction: discord.Interaction):
    print(f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Received /ping command from {interaction.user.name} ({interaction.user.id})")
    await interaction.response.send_message("Pong! 🏓 Bot is active and ready to scrape.")

@bot.tree.command(name="trending", description="Get a summary of today's trending GitHub repositories!")
async def trending(interaction: discord.Interaction):
    # Defer the response because scraping and generating takes time
    await interaction.response.defer(thinking=True)
    
    try:
        repos = get_trending_repos()
        if not repos:
            await interaction.followup.send("No trending repositories found today. GitHub might have changed their layout.")
            return
            
        summary = summarize_repos(repos)
        
        # Ensure we don't hit Discord's 2000 character limit per message
        if len(summary) > 2000:
            # We split the message if it's too long
            chunks = [summary[i:i+1990] for i in range(0, len(summary), 1990)]
            await interaction.followup.send(content=f"**🔥 Today's GitHub Trends!** (1/{len(chunks)})")
            
            for index, chunk in enumerate(chunks):
                if index == 0:
                    await interaction.channel.send(content=chunk)
                else:
                    await interaction.channel.send(content=f"(Part {index+1}/{len(chunks)})\n{chunk}")
        else:
            await interaction.followup.send(content=f"**🔥 Today's GitHub Trends!**\n\n{summary}")
            
    except Exception as e:
        print(f"Error handling /trending command: {e}")
        await interaction.followup.send(f"An error occurred while fetching the trends... Please check the bot logs.")

# Helper task to run every 24 hours
@tasks.loop(hours=24)
async def daily_update():
    if not DAILY_CHANNEL_ID:
        return
        
    channel = bot.get_channel(int(DAILY_CHANNEL_ID))
    if not channel:
        print(f"Could not find channel with ID {DAILY_CHANNEL_ID}. Make sure the bot is in that server/channel.")
        return
        
    print(f"Running automated daily scrape for channel {DAILY_CHANNEL_ID}...")
    try:
        repos = get_trending_repos()
        if not repos:
            return
            
        summary = summarize_repos(repos)
        
        date_str = datetime.datetime.now().strftime("%Y-%m-%d")
        
        if len(summary) > 2000:
            chunks = [summary[i:i+1990] for i in range(0, len(summary), 1990)]
            await channel.send(content=f"## 🤖 Automated Daily GitHub Trends ({date_str})")
            for index, chunk in enumerate(chunks):
                await channel.send(content=chunk)
        else:
            await channel.send(content=f"## 🤖 Automated Daily GitHub Trends ({date_str})\n\n{summary}")
            
    except Exception as e:
        print(f"Failed to send daily update: {e}")

if __name__ == '__main__':
    bot.run(TOKEN)
