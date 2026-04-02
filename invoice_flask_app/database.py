DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "invoice_user",
    "password": "password123",
    "database": "invoice_system"
}

def get_connection():
    import mysql.connector
    return mysql.connector.connect(**DB_CONFIG)

def save_invoice(data):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO invoices 
    (name, amount, vendor_name, invoice_no, date, total, currency)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    name = data.get('name', 'Unknown')
    amount = data.get('amount', 0)

    vendor_name = data.get('vendor_name', name)
    invoice_no = data.get('invoice_no', '')
    date = data.get('date', None)
    total = data.get('total', amount)
    currency = data.get('currency', 'INR')

    cursor.execute(query, (
        name, amount,
        vendor_name, invoice_no,
        date, total, currency
    ))

    conn.commit()
    invoice_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return invoice_id

def get_invoice(invoice_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM invoices WHERE id=%s", (invoice_id,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result

def update_invoice(invoice_id, data):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE invoices 
    SET vendor_name=%s, invoice_no=%s, date=%s, total=%s, currency=%s
    WHERE id=%s
    """

    cursor.execute(query, (
        data.get('vendor_name'),
        data.get('invoice_no'),
        data.get('date'),
        data.get('total'),
        data.get('currency'),
        invoice_id
    ))

    conn.commit()
    cursor.close()
    conn.close()

def get_all_invoices():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM invoices")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result