import os
import uuid
from datetime import datetime
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

# 1. Create the 'app' variable FIRST
app = Flask(__name__)

# 2. Configure the Upload Folder
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure the upload directory exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Simulated Cloud Database
cloud_db_storage = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/report', methods=['POST'])
def create_report():
    # Get text data from the form
    location = request.form.get('location')
    disaster_type = request.form.get('type')
    description = request.form.get('description')
    
    # Handle Image File
    image_url = None
    if 'image' in request.files:
        file = request.files['image']
        if file.filename != '':
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            image_url = f'/static/uploads/{filename}'

    # Create the report object
    new_report = {
        'id': str(uuid.uuid4()),
        'location': location,
        'type': disaster_type,
        'description': description,
        'image': image_url,
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'priority': 'High' if disaster_type in ['Fire', 'Earthquake'] else 'Medium'
    }
    
    cloud_db_storage.append(new_report)
    return jsonify({"message": "Report & Image Synced to Cloud!", "status": "Success"}), 201

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', reports=cloud_db_storage)

if __name__ == '__main__':
    app.run(debug=True)