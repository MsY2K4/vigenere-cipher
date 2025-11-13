#  Vigenère Cipher Web App

## Overview
This project is a modern implementation of the **Vigenère Cipher**, one of the classic methods of text encryption.  
It provides a **clean dark-themed web interface** built with **Flask**, where users can **encode** or **decode** text using a secret key — and even choose a **level of encryption depth** for stronger multi-layer encoding.

---

## What is the Vigenère Cipher?
The **Vigenère Cipher** is a **polyalphabetic substitution cipher** invented in the 16th century.  
It encrypts a message by shifting each letter of the plaintext using a repeating key.

Each letter of the key determines how far to shift each letter of the message.  
If `K = +10`, then `H` becomes `R`, and so on.

The cipher is simple yet effective — but it can be broken with modern cryptanalysis.

---

## Features Added in This Project

### 1. **Interactive Web Interface**
- Built with **Flask** (Python)
- Clean **dark theme** using black, white, and gray colors
- Two input fields:
  - **Paragraph** (the text to encode/decode)
  - **Key** (the encryption key)
- A toggle to select between **Encode** and **Decode**

---

### 2. **Encryption Level System **
We’ve extended the classic cipher by introducing **multi-layer encryption**.

- **Level 1** → Standard Vigenère Cipher  
- **Level 2** → The ciphertext from Level 1 is **encoded again** using the same key  
- **Level 3+** → The process repeats, adding more encryption layers

Each level re-encrypts the previous result, creating a deeper, more complex ciphertext.  
While this is **no longer a traditional Vigenère cipher**, it demonstrates how layering can increase encryption complexity.

---

### 3. **Decryption Logic**
Decryption works in reverse — the text is **decoded as many times as the chosen level**.  
For example, a message encrypted at Level 3 must be decoded **three times** to retrieve the original message.

---


## How It Works (Simplified)

1. User enters:
   - Text (paragraph)
   - Key
   - Mode (Encode / Decode)
   - Level (1–5)

2. The app runs the Vigenère algorithm:
   - For each character:
     - Shift it forward (encode) or backward (decode) based on the key letter.
     - Skip non-alphabetic characters.

3. If Level > 1:
   - Repeat the same process multiple times on the result.

4. The final encrypted or decrypted text is displayed instantly.

---

## Tech Stack

- **Python 3**
- **Flask** – backend web framework
- **HTML + CSS (dark theme)** – frontend
- **Vigenère Cipher algorithm** implemented in Python

---

## How to Run

1. Clone or download the project
2. Install dependencies:
   ```bash
   pip install flask
3. Run the app:
   ```bash
   python code.py
4. Open your browser and visit:
   ```bash
   http://127.0.0.1:5000
