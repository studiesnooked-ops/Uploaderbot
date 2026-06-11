"""
Telegram Broadcast Bot
Upload content and broadcast to multiple groups/channels
"""

import os
import json
import logging
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from datetime import datetime

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Bot configuration
API_ID = int(os.environ.get("API_ID"))
API_HASH = os.environ.get("API_HASH")
BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = int(os.environ.get("ADMIN_ID"))

# Initialize bot
app = Client("broadcast_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# Storage for channels/groups and content
STORAGE_FILE = "broadcast_data.json"

def load_data():
    """Load broadcast data from JSON file"""
    if os.path.exists(STORAGE_FILE):
        with open(STORAGE_FILE, 'r') as f:
            return json.load(f)
    return {
        "channels": [],
        "groups": [],
        "content": []
    }

def save_data(data):
    """Save broadcast data to JSON file"""
    with open(STORAGE_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def is_admin(user_id):
    """Check if user is admin"""
    return user_id == ADMIN_ID

# ============= START COMMAND =============
@app.on_message(filters.command("start"))
async def start(client, message: Message):
    """Start command"""
    if is_admin(message.from_user.id):
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("➕ Add Channel", callback_data="add_channel")],
            [InlineKeyboardButton("➕ Add Group", callback_data="add_group")],
            [InlineKeyboardButton("📝 Broadcast", callback_data="broadcast_menu")],
            [InlineKeyboardButton("📋 View Channels/Groups", callback_data="view_targets")]
        ])
        
        await message.reply_text(
            "🤖 **Broadcast Bot**\n\n"
            "Welcome! I can help you broadcast messages to multiple groups/channels.\n\n"
            "Choose an option:",
            reply_markup=keyboard
        )
    else:
        await message.reply_text("❌ You are not authorized to use this bot.")

# ============= ADD CHANNEL =============
@app.on_message(filters.command("addchannel") & filters.private)
async def add_channel_cmd(client, message: Message):
    """Add channel by command"""
    if not is_admin(message.from_user.id):
        return
    
    args = message.text.split()
    if len(args) < 2:
        await message.reply_text(
            "Usage: /addchannel @channel_username\n"
            "or /addchannel -100123456789 (channel_id)"
        )
        return
    
    channel = args[1]
    data = load_data()
    
    if channel not in data["channels"]:
        data["channels"].append(channel)
        save_data(data)
        await message.reply_text(f"✅ Channel {channel} added!")
    else:
        await message.reply_text(f"⚠️ Channel {channel} already exists!")

# ============= ADD GROUP =============
@app.on_message(filters.command("addgroup") & filters.private)
async def add_group_cmd(client, message: Message):
    """Add group by command"""
    if not is_admin(message.from_user.id):
        return
    
    args = message.text.split()
    if len(args) < 2:
        await message.reply_text(
            "Usage: /addgroup @group_username\n"
            "or /addgroup -100123456789 (group_id)"
        )
        return
    
    group = args[1]
    data = load_data()
    
    if group not in data["groups"]:
        data["groups"].append(group)
        save_data(data)
        await message.reply_text(f"✅ Group {group} added!")
    else:
        await message.reply_text(f"⚠️ Group {group} already exists!")

# ============= VIEW TARGETS =============
@app.on_message(filters.command("viewtargets") & filters.private)
async def view_targets_cmd(client, message: Message):
    """View all channels and groups"""
    if not is_admin(message.from_user.id):
        return
    
    data = load_data()
    
    text = "📋 **Current Broadcast Targets:**\n\n"
    
    if data["channels"]:
        text += "**📢 Channels:**\n"
        for i, ch in enumerate(data["channels"], 1):
            text += f"{i}. {ch}\n"
    else:
        text += "**📢 Channels:** None added yet\n"
    
    if data["groups"]:
        text += "\n**👥 Groups:**\n"
        for i, gr in enumerate(data["groups"], 1):
            text += f"{i}. {gr}\n"
    else:
        text += "\n**👥 Groups:** None added yet\n"
    
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🔄 Refresh", callback_data="view_targets")]
    ])
    
    await message.reply_text(text, reply_markup=keyboard)

# ============= HANDLE CONTENT UPLOAD =============
@app.on_message(filters.document | filters.photo | filters.video | filters.audio)
async def handle_content(client, message: Message):
    """Handle uploaded content"""
    if not is_admin(message.from_user.id):
        return
    
    try:
        file_id = None
        content_type = None
        caption = message.caption or "Content from bot"
        
        if message.document:
            file_id = message.document.file_id
            content_type = "document"
        elif message.photo:
            file_id = message.photo.file_id
            content_type = "photo"
        elif message.video:
            file_id = message.video.file_id
            content_type = "video"
        elif message.audio:
            file_id = message.audio.file_id
            content_type = "audio"
        
        if file_id:
            data = load_data()
            content = {
                "file_id": file_id,
                "type": content_type,
                "caption": caption,
                "timestamp": datetime.now().isoformat()
            }
            data["content"].append(content)
            save_data(data)
            
            keyboard = InlineKeyboardMarkup([
                [InlineKeyboardButton("📤 Broadcast This", callback_data=f"broadcast_content_{len(data['content'])-1}")]
            ])
            
            await message.reply_text(
                f"✅ Content saved! ({content_type})\n\n"
                f"Caption: {caption}",
                reply_markup=keyboard
            )
    except Exception as e:
        logger.error(f"Error handling content: {e}")
        await message.reply_text(f"❌ Error: {str(e)}")

# ============= BROADCAST MESSAGE =============
@app.on_message(filters.command("broadcast") & filters.private)
async def broadcast_text(client, message: Message):
    """Broadcast text message"""
    if not is_admin(message.from_user.id):
        return
    
    text = message.text.replace("/broadcast ", "", 1)
    
    if not text:
        await message.reply_text("Usage: /broadcast Your message here")
        return
    
    data = load_data()
    targets = data["channels"] + data["groups"]
    
    if not targets:
        await message.reply_text("❌ No channels or groups added!")
        return
    
    await message.reply_text(f"📤 Broadcasting to {len(targets)} targets...")
    
    success = 0
    failed = 0
    
    for target in targets:
        try:
            await app.send_message(chat_id=target, text=text)
            success += 1
        except Exception as e:
            logger.error(f"Failed to send to {target}: {e}")
            failed += 1
    
    await message.reply_text(
        f"✅ **Broadcast Complete!**\n\n"
        f"✓ Success: {success}\n"
        f"✗ Failed: {failed}"
    )

# ============= BROADCAST CONTENT =============
async def broadcast_content(client, content_index):
    """Broadcast saved content to all targets"""
    data = load_data()
    
    if content_index >= len(data["content"]):
        logger.error("Content index out of range")
        return
    
    content = data["content"][content_index]
    targets = data["channels"] + data["groups"]
    
    if not targets:
        logger.error("No targets found")
        return
    
    success = 0
    failed = 0
    
    for target in targets:
        try:
            if content["type"] == "document":
                await app.send_document(
                    chat_id=target,
                    document=content["file_id"],
                    caption=content["caption"]
                )
            elif content["type"] == "photo":
                await app.send_photo(
                    chat_id=target,
                    photo=content["file_id"],
                    caption=content["caption"]
                )
            elif content["type"] == "video":
                await app.send_video(
                    chat_id=target,
                    video=content["file_id"],
                    caption=content["caption"]
                )
            elif content["type"] == "audio":
                await app.send_audio(
                    chat_id=target,
                    audio=content["file_id"],
                    caption=content["caption"]
                )
            success += 1
        except Exception as e:
            logger.error(f"Failed to send to {target}: {e}")
            failed += 1
    
    return success, failed

# ============= REMOVE CHANNEL =============
@app.on_message(filters.command("removechannel") & filters.private)
async def remove_channel_cmd(client, message: Message):
    """Remove channel"""
    if not is_admin(message.from_user.id):
        return
    
    args = message.text.split()
    if len(args) < 2:
        await message.reply_text("Usage: /removechannel @channel_username")
        return
    
    channel = args[1]
    data = load_data()
    
    if channel in data["channels"]:
        data["channels"].remove(channel)
        save_data(data)
        await message.reply_text(f"✅ Channel {channel} removed!")
    else:
        await message.reply_text(f"❌ Channel {channel} not found!")

# ============= REMOVE GROUP =============
@app.on_message(filters.command("removegroup") & filters.private)
async def remove_group_cmd(client, message: Message):
    """Remove group"""
    if not is_admin(message.from_user.id):
        return
    
    args = message.text.split()
    if len(args) < 2:
        await message.reply_text("Usage: /removegroup @group_username")
        return
    
    group = args[1]
    data = load_data()
    
    if group in data["groups"]:
        data["groups"].remove(group)
        save_data(data)
        await message.reply_text(f"✅ Group {group} removed!")
    else:
        await message.reply_text(f"❌ Group {group} not found!")

# ============= HELP COMMAND =============
@app.on_message(filters.command("help") & filters.private)
async def help_cmd(client, message: Message):
    """Show help"""
    if not is_admin(message.from_user.id):
        return
    
    help_text = """
📚 **Bot Commands:**

**Setup:**
/addchannel @channel_name - Add channel
/addgroup @group_name - Add group
/viewtargets - View all targets
/removechannel @channel_name - Remove channel
/removegroup @group_name - Remove group

**Broadcasting:**
/broadcast Your message - Send text to all targets
Simply upload files/photos/videos - Save content
Then use inline buttons to broadcast

**Other:**
/help - Show this message
/stats - Show stats
"""
    
    await message.reply_text(help_text)

# ============= STATS COMMAND =============
@app.on_message(filters.command("stats") & filters.private)
async def stats_cmd(client, message: Message):
    """Show statistics"""
    if not is_admin(message.from_user.id):
        return
    
    data = load_data()
    
    stats_text = f"""
📊 **Bot Statistics:**

📢 Channels: {len(data['channels'])}
👥 Groups: {len(data['groups'])}
📁 Saved Content: {len(data['content'])}
"""
    
    await message.reply_text(stats_text)

# ============= RUN BOT =============
if __name__ == "__main__":
    logger.info("🤖 Bot is starting...")
    app.run()
