# HeyQT 🤖

A Python-based Discord bot built with `discord.py v2+`, designed for speed, modularity, and smooth interaction.

---

## Features

- **Moderation** — kick and ban members with permission checks and helpful error messages
- **Server Insights** — analyze message reactions and view server boost stats
- **Modular cog architecture** — features are split into separate files, making the bot easy to extend
- **Auto-loads extensions** — all cogs in the `cogs/` directory are automatically discovered and loaded on startup
- **Secure configuration** — bot token is managed via a `.env` file using `python-dotenv`, keeping credentials out of source code

---

## Commands

### 🔍 Insights

| Command | Usage | Description |
|---------|-------|-------------|
| `!hello` | `!hello` | Bot replies with a friendly greeting mentioning your username |
| `!reactions` | `!reactions <message_id>` | Lists every reaction emoji and its count on a given message in the current channel |
| `!subs` | `!subs` | Shows the server's current Nitro boost count |

### 🛡️ Moderation

| Command | Usage | Description | Required Permission |
|---------|-------|-------------|---------------------|
| `!kick` | `!kick @member [reason]` | Kicks the mentioned member from the server | `Kick Members` |
| `!ban` | `!ban @member [reason]` | Bans the mentioned member from the server | `Ban Members` |

> **Note:** Moderation commands include self-action protection (you can't kick or ban yourself) and return clear error messages for missing permissions or invalid members.

---

## Project Structure

```
HeyQT/
├── bot.py              # Entry point — initializes the bot and loads cogs
├── cogs/
│   ├── insights.py     # Reaction analysis and server boost commands
│   └── moderation.py   # Kick and ban commands
├── .env                # Environment variables (not committed)
├── requirements.txt    # Python dependencies
└── .gitignore
```

---

## Getting Started

### Prerequisites

- Python 3.8+
- A Discord bot token ([create one here](https://discord.com/developers/applications))
- Bot must have the following intents enabled in the Developer Portal:
  - Message Content Intent
  - Server Members Intent

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/ravnish1/HeyQT.git
   cd HeyQT
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the root directory:
   ```
   DISCORD_TOKEN=your_token_here
   ```

5. Run the bot:
   ```bash
   python bot.py
   ```

---

## Tech Stack

- **Python** — core language
- **discord.py v2+** — Discord API wrapper
- **python-dotenv** — environment variable management

---

## License

MIT
