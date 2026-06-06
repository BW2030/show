import os
import cloudinary
import cloudinary.uploader
import cloudinary.api
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

cloudinary.config(
    cloud_name=os.environ.get('CLOUDINARY_CLOUD_NAME'),
    api_key=os.environ.get('CLOUDINARY_API_KEY'),
    api_secret=os.environ.get('CLOUDINARY_API_SECRET')
)

@app.route('/')
def slideshow():
    return render_template('slideshow.html')

@app.route('/upload')
def upload_page():
    return render_template('upload.html')

@app.route('/api/photos')
def get_photos():
    try:
        result = cloudinary.api.resources(
            type='upload',
            resource_type='image',
            prefix='diashow/',
            max_results=100,
            direction='desc'
        )
        urls = [r['secure_url'] for r in result.get('resources', [])]
        return jsonify(urls)
    except Exception:
        return jsonify([])

@app.route('/api/upload', methods=['POST'])
def upload_photo():
    if 'photo' not in request.files:
        return jsonify({'error': 'Kein Foto'}), 400
    file = request.files['photo']
    if not file.filename:
        return jsonify({'error': 'Leere Datei'}), 400
    try:
        result = cloudinary.uploader.upload(file, folder='diashow', resource_type='image')
        return jsonify({'url': result['secure_url']})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
