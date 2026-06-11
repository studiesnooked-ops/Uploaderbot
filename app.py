import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Telegram Broadcast Bot</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            margin: 0;
            padding: 20px;
        }
        .container {
            background: white;
            border-radius: 15px;
            padding: 40px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            max-width: 600px;
            width: 100%;
        }
        h1 {
            color: #667eea;
            margin: 0 0 10px 0;
            font-size: 2.5em;
        }
        .subtitle {
            color: #999;
            margin-bottom: 30px;
        }
        .status {
            background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
            border-radius: 10px;
            padding: 20px;
            margin: 20px 0;
            color: white;
            text-align: center;
        }
        .status p {
            margin: 10px 0;
            font-size: 1.1em;
        }
        .features {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 20px;
            margin: 20px 0;
        }
        .features h3 {
            color: #667eea;
            margin-top: 0;
        }
        .features ul {
            list-style: none;
            padding: 0;
            margin: 0;
        }
        .features li {
            padding: 8px 0;
            border-bottom: 1px solid #eee;
            color: #555;
        }
        .features li:last-child {
            border-bottom: none;
        }
        .features li:before {
            content: "✓ ";
            color: #84fab0;
            font-weight: bold;
            margin-right: 10px;
        }
        .commands {
            background: #f0f7ff;
            border-left: 4px solid #667eea;
            border-radius: 5px;
            padding: 20px;
            margin: 20px 0;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
        }
        .commands h3 {
            margin-top: 0;
            color: #667eea;
        }
        .command {
            background: white;
            padding: 10px;
            margin: 5px 0;
            border-radius: 5px;
            color: #333;
        }
        .footer {
            text-align: center;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #eee;
            color: #999;
            font-size: 0.9em;
        }
        .emoji {
            font-size: 3em;
            text-align: center;
            margin: 20px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="emoji">📢</div>
        <h1>Broadcast Bot</h1>
        <p class="subtitle">Send messages to multiple channels & groups at once</p>
        
        <div class="status">
            <p><strong>✅ Bot is Running</strong></p>
            <p style="font-size: 0.9em; margin: 0;">Ready to broadcast content</p>
        </div>
        
        <div class="features">
            <h3>🎯 Features</h3>
            <ul>
                <li>Add multiple channels and groups</li>
                <li>Broadcast text messages</li>
                <li>Upload and share files, photos, videos</li>
                <li>Send audio content</li>
                <li>Admin-only access</li>
                <li>Save content library</li>
                <li>View statistics</li>
            </ul>
        </div>
        
        <div class="commands">
            <h3>📝 Quick Commands</h3>
            <div class="command">/start - Open main menu</div>
            <div class="command">/addchannel @channel - Add channel</div>
            <div class="command">/addgroup @group - Add group</div>
            <div class="command">/broadcast message - Send text</div>
            <div class="command">/viewtargets - View all targets</div>
            <div class="command">/stats - Show statistics</div>
            <div class="command">/help - Show all commands</div>
        </div>
        
        <div class="features">
            <h3>🚀 How to Use</h3>
            <ul>
                <li>Add your channels/groups to target</li>
                <li>Upload content or type messages</li>
                <li>Click broadcast button</li>
                <li>Content sent to all targets</li>
            </ul>
        </div>
        
        <div class="footer">
            <p>Powered by Pyrogram</p>
            <p>© 2024 - All rights reserved</p>
        </div>
    </div>
</body>
</html>
"""

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "broadcast-bot"}), 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port, debug=False)
