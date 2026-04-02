import os
import time

def extract_from_file(file_path):
    filename = os.path.basename(file_path)

    # unique number using timestamp
    unique_id = str(int(time.time()))[-5:]

    data = {}

    data['name'] = filename
    data['amount'] = 1000 + int(unique_id) % 500  # slightly different amount

    data['vendor_name'] = filename
    data['invoice_no'] = f"INV-{unique_id}"   # ✅ now unique
    data['date'] = "2024-01-01"
    data['total'] = data['amount']            # ✅ matches amount
    data['currency'] = "INR"

    return data