# 🚀 GitHub Trending Repo Bot (Discord Edition)

A beautifully simple Discord Bot that automatically scrapes the [GitHub Trending Page](https://github.com/trending) daily and utilizes Google's **Gemini 3.1 Pro** (`gemini-3.1-pro-preview-customtools`) AI model to synthesize a clean, engaging markdown list of the hottest open-source projects. 

## ✨ Features
* **Zero Dependencies**: Native fetching means no bloated headless browsers needed.
* **Slash Commands**: Use `/trending` to manually trigger an immediate fetch and summary in any server channel, or `/ping` to check bot status.
* **Set-and-Forget Daily Updates**: Automatically dumps a markdown summary into a designated channel every single 24-hours.
* **Docker Ready**: Includes simple scripts to spin up the container and leave it running forever.

---

## 🔑 Setup & Requirements

1. **Python 3.11+** (if running natively).
2. A **Discord Bot Token**: Create an application on the [Discord Developer Portal](https://discord.com/developers/applications). Your bot requires the `bot` and `applications.commands` scopes, alongside the `Send Messages` permission.
3. A **Gemini API Key**: Grab one for free from Google AI Studio.

### ⚙️ Configuration

1. Copy the `.env.example` file to a new file named `.env`.
2. Open your new `.env` file and insert your API keys.
3. (Optional) Provide a `DAILY_UPDATE_CHANNEL_ID` if you want the daily automated 24-hour broadcast to a specific text channel.

---

## 🐳 Running with Docker (Recommended)

The easiest way to keep your bot running 24/7. *Requires Docker Desktop or Engine to be installed.*

### Windows Users
* Double-click **`start_docker.bat`** to build the image and start the bot in the background.
* Double-click **`stop_docker.bat`** to bring the bot offline.

### Linux / macOS Users
* Run `./start_docker.sh` to build and deploy.
* Run `./stop_docker.sh` to take the bot offline.

*Note: You can view the live console logs at any time by running `docker logs -f github-repo-bot`.*

---

## 💻 Running Natively (Without Docker)

1. Ensure Python 3.11 is installed.
2. Open a terminal and install the requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the bot!
   - On Windows: Double-click **`run.bat`** (or execute it via CLI).
   - On Linux/macOS: Execute **`./run.sh`**.

Leave the terminal open, and enjoy your fresh GitHub insights directly inside Discord!
