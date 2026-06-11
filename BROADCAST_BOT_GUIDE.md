# 📢 Telegram Broadcast Bot - Setup & Deployment Guide

## 🎯 What This Bot Does

This bot allows you to:
- ✅ Add multiple channels and groups
- ✅ Broadcast text messages to all targets
- ✅ Upload and share files, photos, videos
- ✅ Post content on behalf of the bot
- ✅ Manage everything from Telegram

---

## 📋 Prerequisites

You need:
1. **Telegram account**
2. **GitHub account** (for code hosting)
3. **Render account** (free deployment)
4. **Bot credentials**:
   - `BOT_TOKEN` - from @BotFather
   - `API_ID` - from https://my.telegram.org
   - `API_HASH` - from https://my.telegram.org
   - `ADMIN_ID` - Your Telegram user ID

---

## 🔐 Step 1: Get Your Credentials

### Get BOT_TOKEN:
```
1. Open Telegram
2. Search for @BotFather
3. Send /newbot
4. Choose a name and username
5. Copy the token
```

### Get API_ID & API_HASH:
```
1. Go to https://my.telegram.org
2. Log in with phone number
3. Click "API Development Tools"
4. Create an app (fill the form)
5. Copy api_id and api_hash
```

### Get ADMIN_ID:
```
1. Search for @userinfobot on Telegram
2. Send /start
3. It will show your ID
4. Copy this number
```

---

## 💻 Step 2: Setup Locally (Optional but Recommended)

### Clone or create project:
```bash
mkdir telegram-broadcast-bot
cd telegram-broadcast-bot
```

### Copy all files:
- main.py → broadcast_bot_main.py
- app.py → broadcast_app.py
- requirements.txt → broadcast_requirements.txt
- Dockerfile → broadcast_Dockerfile
- render.yaml → broadcast_render.yaml

### Create .env file:
```bash
cat > .env << EOF
API_ID=YOUR_API_ID
API_HASH=YOUR_API_HASH
BOT_TOKEN=YOUR_BOT_TOKEN
ADMIN_ID=YOUR_ADMIN_ID
EOF
```

### Test locally:
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Run the bot
python main.py
```

---

## 🚀 Step 3: Deploy on Render

### 3.1 Push to GitHub:
```bash
git init
git add .
git commit -m "Add broadcast bot"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/telegram-broadcast-bot.git
git push -u origin main
```

### 3.2 Deploy on Render:

1. Go to https://render.com
2. Click "New +" → "Web Service"
3. Connect GitHub repository
4. Fill in details:
   - **Name**: `telegram-broadcast-bot`
   - **Environment**: Docker
   - **Branch**: main
5. Click "Advanced" and add environment variables:
   - `BOT_TOKEN` = your token
   - `API_ID` = your API ID
   - `API_HASH` = your API hash
   - `ADMIN_ID` = your user ID
6. Click "Create Web Service"

### 3.3 Wait for deployment:
- Check logs in Render dashboard
- Wait for "Build successful"
- Bot is now live!

---

## 📝 Step 4: Add Channels & Groups

### Add a channel:
```
/addchannel @your_channel_name
or
/addchannel -100123456789 (use channel ID)
```

### Add a group:
```
/addgroup @your_group_name
or
/addgroup -100123456789 (use group ID)
```

### View all targets:
```
/viewtargets
```

### Remove a channel:
```
/removechannel @channel_name
```

### Remove a group:
```
/removegroup @group_name
```

---

## 📤 Step 5: Broadcast Content

### Send text message:
```
/broadcast Your message here
```
Message will be sent to ALL added channels and groups!

### Send files/photos/videos:
1. Upload the file to the bot (photo, video, document, etc.)
2. Add a caption (optional)
3. Click the "📤 Broadcast This" button
4. File sent to all targets!

---

## 🎮 All Commands

| Command | Usage | Description |
|---------|-------|-------------|
| /start | - | Open main menu |
| /addchannel | @name or ID | Add channel to targets |
| /addgroup | @name or ID | Add group to targets |
| /broadcast | Your message | Send text to all targets |
| /viewtargets | - | See all channels/groups |
| /removechannel | @name | Remove channel |
| /removegroup | @name | Remove group |
| /stats | - | Show statistics |
| /help | - | Show all commands |

---

## 🎯 How to Get Channel/Group IDs

### For channels:
```
1. Open the channel
2. Click the channel name at top
3. Click the share icon
4. Copy channel name or ID
5. Or use @username
```

### For groups:
```
1. Open the group
2. Click group name at top
3. Note the ID in URL or:
   - Add bot to group
   - Send any message
   - Bot logs will show group ID
```

---

## 📊 Features Explained

### Admin-Only:
- Only your ADMIN_ID can use the bot
- Prevents unauthorized broadcasting

### Content Storage:
- Saves uploaded files with IDs
- Reuse content without re-uploading
- JSON storage on Render

### Broadcasting:
- Sends to all targets simultaneously
- Shows success/failure count
- Works with any content type

### Safety:
- Error handling for failed targets
- Detailed logging
- Graceful failure handling

---

## 🐛 Troubleshooting

### Bot doesn't respond?
```
1. Check Render logs
2. Verify BOT_TOKEN is correct
3. Ensure ADMIN_ID is your ID
4. Restart the service
```

### Can't add channels?
```
1. Use correct format: @username or -100ID
2. Make bot admin in channel
3. Ensure bot has permissions
4. Try with channel ID instead
```

### Message not sending?
```
1. Check Render logs
2. Bot must be admin in target
3. Channel must be public or bot added
4. Check permissions
```

### Files not uploading?
```
1. Check file size (Telegram limit: 2GB)
2. Supported: photo, video, audio, document
3. Caption is optional
4. Wait for upload to complete
```

---

## 🔒 Security Tips

1. **Keep ADMIN_ID secret** - Only you should know it
2. **Never share BOT_TOKEN** - It's like a password
3. **Use .env locally** - Add to .gitignore
4. **Don't commit secrets** - Use Render env vars
5. **Make bot admin carefully** - Only in channels you control

---

## 📈 Use Cases

### 1. News Distribution
- Add all your group channels
- /broadcast Breaking news!
- Reaches everyone instantly

### 2. Document Sharing
- Upload important docs
- Broadcast to team groups
- Everyone gets latest version

### 3. Content Marketing
- Upload promotional videos
- Share across channels
- Track engagement

### 4. Team Updates
- Send company announcements
- Broadcast to all departments
- Ensures everyone informed

### 5. Educational Material
- Share lectures
- Distribute study materials
- Broadcast announcements

---

## 🚀 Advanced Tips

### Bulk Add Channels:
```python
# Edit main.py to add channels at startup
channels = [
    "@channel1",
    "@channel2",
    "@channel3"
]
```

### Scheduled Broadcasting:
```python
# Add this to main.py:
from apscheduler.schedulers.asyncio import AsyncIOScheduler

scheduler = AsyncIOScheduler()
scheduler.add_job(broadcast_daily, 'cron', hour=9)
scheduler.start()
```

### Database Storage:
Instead of JSON, use MongoDB or PostgreSQL:
```python
# Replace JSON with database
# More scalable for many channels/groups
```

---

## 📞 Support & Resources

- **Pyrogram Docs**: https://docs.pyrogram.org
- **Telegram Bot API**: https://core.telegram.org/bots/api
- **Render Docs**: https://render.com/docs
- **GitHub**: https://github.com

---

## ✅ Checklist

Before deploying:
- [ ] BOT_TOKEN from @BotFather
- [ ] API_ID from my.telegram.org
- [ ] API_HASH from my.telegram.org
- [ ] ADMIN_ID (your user ID)
- [ ] Code pushed to GitHub
- [ ] All env vars set on Render
- [ ] Bot tested locally (optional)
- [ ] Bot responds to /start

---

## 🎉 You're Ready!

Your broadcast bot is now:
- ✅ Deployed on Render
- ✅ Running 24/7
- ✅ Ready to broadcast
- ✅ Accessible from Telegram

**Start broadcasting!** 📢

---

## 📝 File Structure

```
telegram-broadcast-bot/
├── main.py              # Bot logic
├── app.py               # Flask server
├── requirements.txt     # Dependencies
├── Dockerfile           # Docker setup
├── render.yaml          # Render config
├── .env                 # Local env (not in git)
├── .gitignore           # Ignore secrets
└── broadcast_data.json  # Saved channels/groups
```

---

**Status**: Production Ready ✅
**Updated**: 2024
**Support**: Telegram @support
