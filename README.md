# 📢 Telegram Broadcast Bot

Send messages and content to multiple Telegram channels and groups simultaneously.

## ✨ Features

- ✅ Add unlimited channels and groups
- ✅ Broadcast text messages to all targets
- ✅ Upload and share files, photos, videos
- ✅ Admin-only access for security
- ✅ Save and reuse content
- ✅ View statistics
- ✅ 24/7 uptime on Render
- ✅ Completely free

## 🚀 Quick Start

### 1. Get Your Credentials (2 minutes)
- `BOT_TOKEN` from @BotFather on Telegram
- `API_ID` & `API_HASH` from https://my.telegram.org
- `ADMIN_ID` your Telegram user ID

### 2. Deploy (3 minutes)
```bash
git push
```
Then deploy on Render with environment variables.

### 3. Start Broadcasting
```
/start          - Open menu
/addchannel     - Add channel
/broadcast      - Send message
```

## 📖 Documentation

- **BROADCAST_QUICK_START.md** - 5-minute setup
- **BROADCAST_BOT_GUIDE.md** - Complete guide

## 📋 Commands

```
/start              Open main menu
/addchannel @name   Add channel to targets
/addgroup @name     Add group to targets
/broadcast message  Send text to all targets
/viewtargets        See all targets
/stats              Show statistics
/help               Show all commands
```

## 🎯 Use Cases

- News distribution
- Team announcements
- Content marketing
- Educational material
- Document sharing

## 🔒 Security

- Admin-only access
- No secrets in code
- Environment variable based
- .gitignore prevents accidents

## 📁 Files

```
main.py             Bot logic
app.py              Flask server
requirements.txt    Dependencies
Dockerfile          Container setup
render.yaml         Deployment config
vars.py             Configuration
.gitignore          Ignore secrets
```

## 🌐 Deployment

Deployed on [Render](https://render.com) - Free tier includes:
- 750 hours/month (enough for 24/7)
- Auto-deployment from GitHub
- Health checks
- Logs monitoring

## 💡 Tips

1. Make bot admin in channels/groups
2. Upload once, broadcast many times
3. Use /stats to check what's saved
4. Check Render logs for debugging
5. Keep bot token secret!

## 📞 Support

- Read BROADCAST_BOT_GUIDE.md for detailed help
- Check Render logs for errors
- Verify bot has admin permissions

## 🎉 Ready to Use!

Your bot is production-ready. Just add credentials and deploy!

---

**Status**: ✅ Production Ready  
**Cost**: 💰 FREE  
**Uptime**: 24/7 on Render  
**Support**: Telegram @support
