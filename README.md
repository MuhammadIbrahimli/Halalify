# Halalify

Halalify is a Telegram bot for recording income and expenses and reviewing spending against a small, editable set of Shariah-oriented category rules. The rules use keyword matching from `rules.json`; results are guidance prompts, not religious rulings.

## Features

- Add income and expenses through Telegram
- Review a seven-day report
- Classify expense descriptions as permitted, doubtful, or prohibited based on configured keywords
- Save user and transaction data in the project database
- Send feedback to the bot maintainers

The bot explicitly does not replace advice from a qualified scholar. A category that is not recognized by the configured rules is marked as doubtful for further review.

## Requirements

- Python 3
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- Your Telegram numeric user ID for the administrator setting

## Setup

```bash
git clone https://github.com/MuhammadIbrahimli/Halalify.git
cd Halalify
python -m venv .venv
```

Activate the virtual environment, then install dependencies:

```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file in the project root:

```dotenv
BOT_TOKEN=your_telegram_bot_token
ADMIN_TELEGRAM_ID=your_numeric_telegram_user_id
```

Start the bot:

```bash
python main.py
```

## Telegram commands

- `/start` — show the welcome message and available commands
- `/income` — record income
- `/expense` — record an expense
- `/report` — show the last seven days
- `/feedback` — send feedback

## Configuration and data

Expense categories and their keyword rules are stored in `rules.json`. Add or edit rules there to match the language and categories used by your audience. The database implementation is in `database/`.

Keep `.env` private and do not commit the bot token. Review the rule wording and classifications for your own use before relying on them.