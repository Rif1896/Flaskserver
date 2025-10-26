from flask import Flask, request, render_template_string, redirect
import os

app = Flask(__name__)


def redirect_to_https():
    if request.url.startswith("http://"):
        url = request.url.replace("http://", "https://")
        return redirect(url, code=301)
    

UPLOAD_FOLDER = "C:/Users/rifko/Desktop/Fileserver/Uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Set your password here
UPLOAD_PASSWORD = "noambarak"

# HTML template for upload form
UPLOAD_PAGE = """
<!doctype html>
<title>Upload ZIP</title>
<h1>Upload a ZIP file</h1>
<form method=post enctype=multipart/form-data>
  Password: <input type=password name=password><br><br>
  File: <input type=file name=file><br><br>
  <input type=submit value=Upload>
</form>
<p>{{ message }}</p>
"""

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    message = ''
    if request.method == 'POST':
        password = request.form.get('password', '')
        if password != UPLOAD_PASSWORD:
            message = "Incorrect password!"
        elif 'file' not in request.files:
            message = "No file part"
        else:
            file = request.files['file']
            if file.filename == '':
                message = "No file selected"
            elif file and file.filename.endswith('.zip'):
                filepath = os.path.join(UPLOAD_FOLDER, file.filename)
                file.save(filepath)
                message = f"File saved to {filepath}"
            else:
                message = "Invalid file type (only ZIP allowed)"
    return render_template_string(UPLOAD_PAGE, message=message)

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',            # listens on all local IPs
        port=54321,                 # your chosen port
        debug=True,
        ssl_context=('cert.pem', 'key.pem')  # your self-signed cert and key
    )