# gmail-mark-all-read

A simple Python script that marks all unread messages in your Gmail inbox as read using the Gmail API.

## Features

- Fetches all unread messages with pagination (works with any inbox size)
- Marks them as read in batches of 1000 for maximum efficiency
- Asks for confirmation before making any changes
- Stores OAuth token locally so you only need to log in once

## Prerequisites

- Python 3.7+
- A Google account with Gmail

## Setup

### 1. Install dependencies

```bash
pip install google-auth google-auth-oauthlib google-api-python-client
```

### 2. Create a Google Cloud project & credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project (or select an existing one)
3. Navigate to **APIs & Services** → **Library** and enable the **Gmail API**
4. Go to **APIs & Services** → **Credentials** → **Create Credentials** → **OAuth 2.0 Client ID**
   - Application type: **Desktop app**
5. Download the credentials file and save it as `credentials.json` in the project folder

### 3. Add yourself as a test user (required while the app is unverified)

1. Go to **APIs & Services** → **OAuth consent screen**
2. Scroll down to **Test users** → **+ Add Users**
3. Enter your Gmail address and save

### 4. Run the script

```bash
python gmail_mark_all_read.py
```

On the first run, a browser window will open for Google login. After successful authorization, a `token.json` file is saved locally — subsequent runs will not require a browser login.

## Usage

```
=== Gmail – Mark All as Read ===

Searching for unread messages...
Total: 3842 unread messages.

Mark 3842 messages as read? [y/N] y
  [████████████████████] 100% (3842/3842)

Done! 3842 messages marked as read.
```

## Security

- `credentials.json` and `token.json` are listed in `.gitignore` and will **never** be committed to the repository
- The script only requests the `gmail.modify` scope — no read access to message content
- OAuth tokens are stored locally on your machine only

## License

MIT
