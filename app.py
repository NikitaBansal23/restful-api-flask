from flask import Flask, flash, request, redirect, url_for, render_template
from PIL import Image
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# place where uploaded file or image will be stored
UPLOAD_FOLDER = 'static/uploads/'

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# set of allowed file extensions
# a few extensions are allowed because we don't want the user to be able to upload everthing there
ALLOWED_EXTENSIONS = set(['png', 'jpg', 'jpeg', 'gif'])

# checks if an extension is valid or not
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/', methods=['POST'])
def upload_image():
    # if file input not selected
    if 'file' not in request.files:
        flash('No file part')
        return redirect(request.url)
    file = request.files['file']

    # if no image is chosen for the file input
    if file.filename == '':
        flash('No image selected for uploading')
        return redirect(request.url)

    # if the file is chosen and its extension is allowed
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        destination=os.path.join(app.config['UPLOAD_FOLDER'], filename)
        img=Image.open(destination)
        # creating a black-white version of the file
        img2=img.convert('L')
        # and pasting/overloaying it on the file itself
        img.paste(img2,(0,0))
        # permanentluy saving the overlayed file in the destination
        img.save(destination)
        filename=destination.rsplit('/',1)[1]
        flash('Image successfully uploaded and displayed below')
        return render_template('index.html', filename=filename)

    # if invalid file extension has been chosen
    else:
        flash('Allowed image types are - png, jpg, jpeg, gif')
        return redirect(request.url)

# redirects the user to the URL for the uploaded file
@app.route('/display/<filename>')
def display_image(filename):
    return redirect(url_for('static', filename='uploads/' + filename), code=301)

if __name__ == "__main__":
    app.run(debug=True)