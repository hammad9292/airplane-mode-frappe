# Copyright (c) 2025, Hammad and contributors
# For license information, please see license.txt

import frappe

def execute(filters=None):
    # Get total shop count
    total_shops = frappe.db.count("Shop")

    # Get counts by status
    occupied = frappe.db.count("Shop", {"status": "Occupied"})
    available = frappe.db.count("Shop", {"status": "Available"})

    # Calculate total rent collected this month
    rent_collected = frappe.db.sql("""
        SELECT SUM(amount)
        FROM `tabRent Payment`
        WHERE MONTH(paid_on) = MONTH(CURDATE())
          AND YEAR(paid_on) = YEAR(CURDATE())
    """)[0][0] or 0

    columns = [
        {"label": "Metric", "fieldname": "metric", "fieldtype": "Data", "width": 250},
        {"label": "Value", "fieldname": "value", "fieldtype": "Float", "width": 150},
    ]

    data = [
        {"metric": "Total Shops", "value": total_shops},
        {"metric": "Occupied Shops", "value": occupied},
        {"metric": "Available Shops", "value": available},
        {"metric": "Rent Collected (This Month)", "value": rent_collected},
    ]

    return columns, data
