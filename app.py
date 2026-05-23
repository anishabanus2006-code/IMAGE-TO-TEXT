from flask import Flask, render_template, request, send_file
import os
from PIL import Image
import pytesseract

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# If Windows:
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["image"]

    path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(path)

    # OCR PROCESS
    text = pytesseract.image_to_string(Image.open(path))

    # Save text file
    text_file = path + ".txt"
    with open(text_file, "w", encoding="utf-8") as f:
        f.write(text)

    return {
        "text": text,
        "download": "/download/" + file.filename
    }


@app.route("/download/<filename>")
def download(filename):
    return send_file("uploads/" + filename + ".txt", as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)