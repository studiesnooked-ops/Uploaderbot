# ⚡ Quick Start - Broadcast Bot (5 Minutes)

## 🎯 In 5 Minutes You Will Have:
- ✅ Working broadcast bot
- ✅ Deployed on Render
- ✅ Able to send messages to multiple channels

---

## 📋 What You Need (Get These First!)

```
BOT_TOKEN:   Get from @BotFather on Telegram
API_ID:      Get from https://my.telegram.org
API_HASH:    Get from https://my.telegram.org
ADMIN_ID:    Your Telegram user ID (from @userinfobot)
```

**⏱️ 2 minutes to get these**

---

## 🚀 Deploy Steps

### Step 1: Prepare Files (1 minute)
```bash
# Create new folder
mkdir broadcast-bot
cd broadcast-bot

# Create files with these names:
- main.py              (rename broadcast_bot_main.py)
- app.py               (rename broadcast_app.py)
- requirements.txt     (rename broadcast_requirements.txt)
- Dockerfile           (rename broadcast_Dockerfile)
- render.yaml          (rename broadcast_render.yaml)
- .gitignore          (rename broadcast_gitignore)
```

### Step 2: Push to GitHub (1 minute)
```bash
git init
git add .
git commit -m "Add broadcast bot"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/broadcast-bot
git push -u origin main
```

### Step 3: Deploy on Render (2 minutes)

1. Go to https://render.com
2. Sign in (or create account)
3. Click "New" → "Web Service"
4. Select your GitHub repo
5. Name: `broadcast-bot`
6. Click "Advanced" and add variables:
   - `BOT_TOKEN` = your bot token
   - `API_ID` = your API ID
   - `API_HASH` = your API hash
   - `ADMIN_ID` = your user ID
7. Click "Create Web Service"
8. Wait for "Build successful" ✅

### Step 4: Test (1 minute)
1. Open Telegram
2. Find your bot
3. Send `/start`
4. You should see the main menu!

---

## 📤 First Broadcast

### Test Text Message:
```
/broadcast Hello everyone!
```

### Test File Upload:
1. Upload a photo/video to the bot
2. Click "Broadcast This"
3. Boom! 📢 Sent to all targets!

---

## 🛠️ Adding Channels/Groups

### Add a channel:
```
/addchannel @my_channel_name
```

### Add a group:
```
/addgroup @my_group_name
```

### View all:
```
/viewtargets
```

---

## ✅ Verification Checklist

```
□ Bot responds to /start
□ /addchannel works
□ /addgroup works
□ /broadcast sends messages
□ File uploads work
□ Bot is in channel/group as admin
□ Messages appear in targets
```

---

## 🚨 Common Issues

| Issue | Fix |
|-------|-----|
| Bot doesn't respond | Check ADMIN_ID is correct |
| Can't add channel | Use @username format, make bot admin |
| Messages don't send | Bot must be admin in target, check Render logs |
| Deploy fails | Verify all env vars are set |

---

## 📊 Status Commands

```
/stats        - See how many channels/groups
/help         - All available commands
/viewtargets  - See your targets
```

---

## 🎉 Done!

Your bot is now:
- ✅ Running on Render
- ✅ Ready to broadcast
- ✅ 24/7 uptime
- ✅ Free to use

**Start broadcasting!** 📢

---

## 📞 Next Steps

1. **Read BROADCAST_BOT_GUIDE.md** - Full documentation
2. **Add your channels/groups** - /addchannel, /addgroup
3. **Test broadcasts** - /broadcast or upload files
4. **Monitor** - Check Render dashboard

---

## 💡 Pro Tips

- Add multiple channels for mass broadcasting
- Upload once, broadcast many times
- Files stay saved (no need to reupload)
- Check /stats to see what's saved
- Use captions for context

---

**Total Time**: 5 minutes ⏱️
**Cost**: FREE 💰
**Status**: READY 🚀
