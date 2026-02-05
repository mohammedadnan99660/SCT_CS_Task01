from flask import Flask, render_template, request

app = Flask(__name__)

def caesar_cipher(text, shift, mode):
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            if mode == "encrypt":
                result += chr((ord(char) - start + shift) % 26 + start)
            else:
                result += chr((ord(char) - start - shift) % 26 + start)
        else:
            result += char
    return result

@app.route("/", methods=["GET", "POST"])
def index():
    text = ""
    result = ""
    shift = 3

    if request.method == "POST":
        text = request.form["text"]
        shift = int(request.form["shift"])
        action = request.form["action"]

        if action == "encrypt":
            result = caesar_cipher(text, shift, "encrypt")
            text = result  # ⭐ THIS IS THE FIX
        elif action == "decrypt":
            result = caesar_cipher(text, shift, "decrypt")
            text = result

    return render_template("index.html", text=text, result=result, shift=shift)

if __name__ == "__main__":
    app.run(debug=True)
