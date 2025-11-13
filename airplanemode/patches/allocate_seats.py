import frappe
import random

def execute():
    """
    Patch to populate the Seat field for all existing Airplane Ticket documents
    that currently have an empty or null seat value.
    """

    # Log start
    frappe.logger().info("🚀 Starting seat allocation patch for Airplane Ticket...")

    # Get all tickets where seat is missing (None or empty string)
    tickets = frappe.get_all(
        "Airplane Ticket",
        filters={"seat": ["in", [None, ""]]},
        pluck="name"
    )

    frappe.logger().info(f"Found {len(tickets)} tickets without seats.")

    # Assign random seat numbers
    for ticket_name in tickets:
        # Generate a random seat: e.g. 14A, 22E, 87B
        seat_number = f"{random.randint(1, 99)}{random.choice(['A', 'B', 'C', 'D', 'E'])}"

        # Update the ticket document directly in DB (without triggering validations)
        frappe.db.set_value("Airplane Ticket", ticket_name, "seat", seat_number)

        # Update the modified timestamp
        frappe.db.set_value("Airplane Ticket", ticket_name, "modified", frappe.utils.now())

        frappe.logger().info(f"✅ Seat assigned for {ticket_name}: {seat_number}")

    # Commit DB changes
    frappe.db.commit()

    frappe.logger().info("🎯 Seat allocation patch completed successfully.")
    print("🎯 Seat allocation patch completed successfully.")
