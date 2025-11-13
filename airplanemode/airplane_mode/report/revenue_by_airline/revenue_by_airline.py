# Copyright (c) 2025, Hammad and contributors
# For license information, please see license.txt



import frappe

def execute(filters=None):
    """
    Script Report: Revenue by Airline
    Shows total ticket revenue per airline (including zero-revenue airlines)
    """

    # 1️⃣ Fetch all airlines (include those with no tickets)
    airlines = frappe.get_all("Airline", fields=["name"])

    data = []
    total_revenue = 0

    # 2️⃣ For each airline, calculate revenue from tickets linked to its airplanes
    for airline in airlines:
        revenue = frappe.db.sql(
            """
            SELECT SUM(t.total_amount)
            FROM `tabAirplane Ticket` t
            JOIN `tabAirplane Flight` f ON t.flight = f.name
            JOIN `tabAirplane` a ON f.airplane = a.name
            WHERE a.airline = %s
            """,
            airline.name,
        )[0][0] or 0

        total_revenue += revenue
        data.append({
            "airline": airline.name,
            "revenue": revenue,
        })

    # 3️⃣ Define report columns
    columns = [
        {"label": "Airline", "fieldname": "airline", "fieldtype": "Link", "options": "Airline", "width": 200},
        {"label": "Revenue", "fieldname": "revenue", "fieldtype": "Currency", "width": 150},
    ]

    # 4️⃣ Chart configuration
    chart = {
        "data": {
            "labels": [d["airline"] for d in data],
            "datasets": [{"name": "Revenue", "values": [d["revenue"] for d in data]}],
        },
        "type": "donut",
        "height": 300,
    }

    # 5️⃣ Summary
    summary = [
        {"label": "Total Revenue", "value": total_revenue, "indicator": "White"},
    ]

    return columns, data, None, chart, summary
