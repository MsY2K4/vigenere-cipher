from flask import Flask, render_template_string, request

app = Flask(__name__)

# --------------------------
# Vigenère cipher functions
# --------------------------

def encode_once(paragraph, key):
    if not key:
        raise ValueError("Key cannot be empty")
    encoded = []
    key = key.upper()
    key_index = 0
    for char in paragraph:
        if char.isalpha():
            is_upper = char.isupper()
            char = char.upper()
            shift = ord(key[key_index % len(key)]) - ord('A')
            encoded_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            if not is_upper:
                encoded_char = encoded_char.lower()
            encoded.append(encoded_char)
            key_index += 1
        else:
            encoded.append(char)
    return ''.join(encoded)

def decode_once(paragraph, key):
    if not key:
        raise ValueError("Key cannot be empty")
    decoded = []
    key = key.upper()
    key_index = 0
    for char in paragraph:
        if char.isalpha():
            is_upper = char.isupper()
            char = char.upper()
            shift = ord(key[key_index % len(key)]) - ord('A')
            decoded_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            if not is_upper:
                decoded_char = decoded_char.lower()
            decoded.append(decoded_char)
            key_index += 1
        else:
            decoded.append(char)
    return ''.join(decoded)

def encode(paragraph, key, level):
    """Encode multiple times according to encryption level."""
    result = paragraph
    for _ in range(level):
        result = encode_once(result, key)
    return result

def decode(paragraph, key, level):
    """Decode multiple times (reverse order)."""
    result = paragraph
    for _ in range(level):
        result = decode_once(result, key)
    return result

# --------------------------
# Web Interface (Dark Theme + Encryption Level)
# --------------------------

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Vigenère Cipher - Advanced</title>
    <style>
        body {
            font-family: "Segoe UI", Arial, sans-serif;
            background-color: #121212;
            color: #e0e0e0;
            margin: 0;
            padding: 40px;
        }
        h1 {
            text-align: center;
            color: #fff;
            font-weight: 400;
            letter-spacing: 1px;
            margin-bottom: 30px;
        }
        form {
            max-width: 600px;
            margin: auto;
            background: #1e1e1e;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 0 20px rgba(255, 255, 255, 0.05);
        }
        label {
            display: block;
            margin-top: 15px;
            color: #bbb;
            font-size: 14px;
        }
        textarea, input, select {
            width: 100%;
            padding: 10px;
            margin-top: 8px;
            background: #2a2a2a;
            color: #f0f0f0;
            border: 1px solid #444;
            border-radius: 6px;
            font-size: 15px;
        }
        textarea:focus, input:focus, select:focus {
            outline: none;
            border-color: #888;
        }
        button {
            width: 100%;
            padding: 12px;
            margin-top: 20px;
            background: #333;
            color: white;
            border: none;
            border-radius: 6px;
            font-size: 16px;
            cursor: pointer;
            transition: background 0.3s ease;
        }
        button:hover {
            background: #555;
        }
        .result {
            margin-top: 25px;
            background: #181818;
            padding: 15px;
            border-radius: 8px;
            border: 1px solid #333;
        }
        .result strong {
            color: #fff;
        }
        p {
            white-space: pre-wrap;
            word-wrap: break-word;
            color: #ddd;
        }
        footer {
            text-align: center;
            margin-top: 40px;
            color: #777;
            font-size: 13px;
        }
    </style>
</head>
<body>
    <h1>🧠 Advanced Vigenère Cipher</h1>
    <form method="post">
        <label>Paragraph:</label>
        <textarea name="paragraph" rows="5" required>{{ paragraph or '' }}</textarea>

        <label>Key:</label>
        <input type="text" name="key" value="{{ key or '' }}" required>

        <label>Encryption Level:</label>
        <input type="number" name="level" min="1" max="10" value="{{ level or 1 }}" required>

        <label>Mode:</label>
        <select name="mode">
            <option value="encode" {% if mode == 'encode' %}selected{% endif %}>Encode</option>
            <option value="decode" {% if mode == 'decode' %}selected{% endif %}>Decode</option>
        </select>

        <button type="submit">Run Cipher</button>

        {% if result %}
        <div class="result">
            <strong>Result (Level {{ level }}):</strong>
            <p>{{ result }}</p>
        </div>
        {% endif %}
    </form>

    <footer>Made with 🖤 | Multi-Layer Vigenère Cipher Experiment</footer>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    paragraph = ""
    key = ""
    mode = "encode"
    level = 1

    if request.method == "POST":
        paragraph = request.form["paragraph"]
        key = request.form["key"]
        mode = request.form["mode"]
        level = int(request.form["level"])

        try:
            if mode == "encode":
                result = encode(paragraph, key, level)
            else:
                result = decode(paragraph, key, level)
        except ValueError as e:
            result = str(e)

    return render_template_string(HTML, result=result, paragraph=paragraph, key=key, mode=mode, level=level)

if __name__ == "__main__":
    app.run(debug=True)
