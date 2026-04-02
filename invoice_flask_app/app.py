import os
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
from extractor import extract_from_file
from database import save_invoice, get_invoice, update_invoice, get_all_invoices

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'bmp', 'tiff', 'tif', 'pdf'}
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# ── Upload Page ──────────────────────────────────────────────
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files.get('invoice_file')
        if not file or file.filename == '':
            return render_template('index.html', error="Please select a file.")
        if not allowed_file(file.filename):
            return render_template('index.html', error="Invalid file type.")
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)

        # Extract data from file
        extracted = extract_from_file(file_path)
        print("Extracted data:", extracted)  # DEBUG: see what keys were returned

        if not extracted:
            return render_template('index.html', error="Could not process file.")

        # Save to database
        invoice_id = save_invoice(extracted)
        return redirect(url_for('review', invoice_id=invoice_id))

    return render_template('index.html')


# ── Review Page ──────────────────────────────────────────────
@app.route('/review/<int:invoice_id>', methods=['GET', 'POST'])
def review(invoice_id):
    invoice = get_invoice(invoice_id)
    if request.method == 'POST':
        updated_data = {
            "vendor_name": request.form.get("vendor_name"),
            "invoice_no":  request.form.get("invoice_no"),
            "date":        request.form.get("date"),
            "total":       request.form.get("total"),
            "currency":    request.form.get("currency"),
        }
        update_invoice(invoice_id, updated_data)
        return redirect(url_for('all_invoices'))
    return render_template('review.html', invoice=invoice)


# ── All Invoices Page ────────────────────────────────────────
@app.route('/invoices')
def all_invoices():
    invoices = get_all_invoices()
    return render_template('invoices.html', invoices=invoices)


if __name__ == '__main__':
    app.run(debug=True)