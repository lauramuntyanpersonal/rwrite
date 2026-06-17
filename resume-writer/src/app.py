from flask import Flask, request, send_file, jsonify
from werkzeug.utils import secure_filename
import os
from processor import process_resume

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), '..', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/upload', methods=['POST'])
def upload():
    if 'resume' not in request.files:
        return jsonify({'error': 'no resume file'}), 400
    file = request.files['resume']
    job_title = request.form.get('job_title', '').strip()
    company = request.form.get('company', '').strip()
    job_description = request.form.get('job_description', '').strip()
    if file.filename == '':
        return jsonify({'error': 'empty filename'}), 400
    filename = secure_filename(file.filename)
    save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(save_path)

    output_path = process_resume(save_path, job_title=job_title, company=company, job_description=job_description)
    if not output_path:
        return jsonify({'error': 'processing failed'}), 500

    out_name = f"Laura Muntyan Resume {job_title if job_title else 'Unknown Title'} {company if company else 'Unknown Company'}.pdf"
    return send_file(output_path, as_attachment=True, download_name=out_name)

if __name__ == '__main__':
    app.run(debug=True)
