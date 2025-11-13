# Copyright (c) 2025, Hammad and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class AirplaneFlight(Document):

	def on_submit(self):

		#When a flight is submitted, mark it as Completed.
		self.status = "Completed"
		frappe.msgprint(f"Flight {self.name} marked as Completed.")

def enqueue_update_tickets_gate(doc, method=None):
    """Enqueue background job when gate number of Airplane Flight changes."""
    if not doc.name:
        return

    frappe.enqueue(
        "airplanemode.airplanemode.doctype.airplane_flight.airplane_flight.update_tickets_gate_job",
        flight_name=doc.name,
        gate_number=doc.get("gate_number"),
        queue="long",
        timeout=600,
    )
def update_tickets_gate_job(flight_name, gate_number):
    """Background job to update all tickets linked to this flight."""
    tickets = frappe.get_all("Airplane Ticket", filters={"flight": flight_name}, fields=["name"])
    for t in tickets:
        try:
            ticket = frappe.get_doc("Airplane Ticket", t.name)
            ticket.db_set("gate_number", gate_number, update_modified=False)
        except Exception:
            frappe.log_error(frappe.get_traceback(), f"update_tickets_gate_job: {t.name}")
