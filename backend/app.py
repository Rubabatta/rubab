from flask import Flask, jsonify
from datetime import date

app = Flask(__name__)

# Sample in-memory inventory for demo endpoints
SAMPLE_INVENTORY = [
    {"sku": "CF-001", "name": "Arabica Beans (1kg)", "category": "Beans", "qty": 12, "unit": "kg", "unit_price": 14.50, "updated": "2026-08-18"},
    {"sku": "CF-002", "name": "Robusta Beans (1kg)", "category": "Beans", "qty": 8, "unit": "kg", "unit_price": 11.00, "updated": "2026-08-17"},
    {"sku": "CF-010", "name": "Whole Milk (L)", "category": "Dairy", "qty": 32, "unit": "L", "unit_price": 0.60, "updated": "2026-08-19"},
]

@app.route('/api/inventory')
def get_inventory():
    return jsonify({"items": SAMPLE_INVENTORY})

@app.route('/api/health')
def health():
    return jsonify({"status": "ok", "date": str(date.today())})

if __name__ == '__main__':
    app.run(debug=True)