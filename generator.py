# generator.py - Builds index.html with random popups & CSS gravity
import random

error_messages = [
    "Task failed successfully.",
    "Keyboard not found. Press F1 to continue.",
    "Warning: Too many frogs in memory.",
    "Reality.exe has stopped responding.",
    "Error 418: I am a teapot.",
    "Your mouse has been reported to the authorities.",
    "Deleting System32... Just kidding. Unless?",
]

# Generate 6 randomly positioned fake error popups
popups_html = ""
for i in range(6):
    msg = random.choice(error_messages)
    top_pos = random.randint(10, 75)   # % from top
    left_pos = random.randint(5, 70)   # % from left
    delay = round(random.uniform(0, 0.5), 2)
    
    popups_html += f"""
    <div class="win95-popup" id="popup-{i}" style="top: {top_pos}%; left: {left_pos}%; animation-delay: {delay}s;">
      <div class="win95-titlebar">
        <span>⚠️ SYSTEM_ERROR_0x00{i}</span>
        <span class="win95-close" onclick="this.parentElement.parentElement.remove()">X</span>
      </div>
      <div class="win95-body">
        <span style="font-size: 2rem;">🛑</span>
        <span>{msg}</span>
      </div>
    </div>
    """

html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>WELCOME TO THE VOID (PYTHON EDITION)</title>
  <link rel="stylesheet" href="weird.css">
  <style>
    body {{
      background-color: #000080;
      color: #00ff00;
      font-family: "Comic Sans MS", cursive, monospace;
      text-align: center;
      overflow-x: hidden;
      padding: 20px;
    }}
    .container {{
      background: rgba(0, 0, 0, 0.85);
      border: 6px ridge #00ffff;
      max-width: 650px;
      margin: 30px auto;
      padding: 25px;
      box-shadow: 15px 15px 0px #ff00ff;
    }}
    button {{
      background: #c0c0c0;
      border: 4px outset #ffffff;
      padding: 12px 20px;
      font-weight: bold;
      cursor: pointer;
      margin: 10px;
    }}
  </style>
</head>
<body>

  <!-- Hidden checkbox that powers pure CSS gravity -->
  <input type="checkbox" id="gravity-toggle">

  <h1>✨ MY WEIRD WEBSITE ✨</h1>

  <div class="container">
    <p class="fallable">⚠️ WARNING: DO NOT BREAK GRAVITY ⚠️</p>
    <p class="fallable">This page was compiled by a Python script.</p>
    
    <div class="fallable">
      <button onclick="alert('Nothing happened!')">🌀 DO NOTHING</button>
      <label for="gravity-toggle" class="gravity-btn">🍎 BREAK GRAVITY</label>
    </div>
  </div>

  <!-- Python-generated popups -->
  {popups_html}

  <script src="chaos.js"></script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_template)

print("Success! Generated index.html with random glitch popups and CSS gravity.")
