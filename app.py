from flask import Flask, request, jsonify , render_template
from scanner import ATSScanner
import pdfplumber
import io

app = Flask(__name__)
scanner = ATSScanner()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/scan', methods=['POST'])
def scan():
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    resume_text = data.get('resume')
    jd_text = data.get('job_description')
    
    if not resume_text or not jd_text:
        return jsonify({"error": "Both resume and job_description required"}), 400
    
    result = scanner.score(resume_text, jd_text)
    return jsonify(result), 200

@app.route('/scan-pdf', methods=['POST'])
def scan_pdf():
    if 'resume' not in request.files:
        return jsonify({"error": "No resume file uploaded"}), 400
    
    file = request.files['resume']
    jd_text = request.form.get('job_description')

    if not jd_text:
        return jsonify({"error": "job_description is required"}), 400

    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400

    if not file.filename.endswith('.pdf'):
        return jsonify({"error": "Only PDF files are supported"}), 400

    pdf_bytes = file.read()
    resume_text = ''
    
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                resume_text += text + '\n'

    if not resume_text.strip():
        return jsonify({"error": "Could not extract text from PDF"}), 400

    result = scanner.score(resume_text, jd_text)
    result['extracted_text_preview'] = resume_text[:300]
    return jsonify(result), 200

if __name__ == '__main__':
    app.run(debug=True)