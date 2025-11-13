# Copyright (c) 2025, Hammad and contributors
# For license information, please see license.txt

import frappe
import random
from frappe.model.document import Document
from frappe.model.naming import make_autoname


class AirplaneTicket(Document):

    def autoname(self):
        """
        Custom naming format:
        <AirLineName>-<AirplaneModel>-<SourceCode>-to-<DestinationCode>-###
        Example: PIA-A320-BOM-to-DXB-001
        """

        # Validate required fields
        if not self.flight:
            frappe.throw("Flight is required for naming.")

        # Fetch the linked Airplane Flight document
        flight_doc = frappe.get_doc("Airplane Flight", self.flight)

        # Fetch related docs via flight
        airplane_doc = frappe.get_doc("Airplane", flight_doc.airplane)
        airline_doc = frappe.get_doc("Airline", airplane_doc.airline)
        source_airport = frappe.get_doc("Airport", flight_doc.source_airport)
        destination_airport = frappe.get_doc("Airport", flight_doc.destination_airport)

        # Build naming pattern
        pattern = f"{airline_doc.name}-{airplane_doc.model}-{source_airport.code}-to-{destination_airport.code}-.###"

        # Generate unique name using frappe's autoname
        self.name = make_autoname(pattern)

    def validate(self):
        """
        Validate is called before saving.
        We'll calculate total amount, check for duplicate add-ons,
        and ensure airplane capacity is not exceeded.
        """
        self.validate_unique_addons()
        self.calculate_total_amount()
        self.check_airplane_capacity()

    def validate_unique_addons(self):
        """Ensure each Add-on Type appears only once in the child table."""
        seen = set()
        for addon in self.add_ons:
            if addon.items in seen:
                frappe.throw(f"Duplicate Add-on Type: {addon.items}")
            seen.add(addon.items)

    def calculate_total_amount(self):
        """Compute total = flight price + sum of add-on amounts."""
        addons_total = sum((addon.rate or 0) for addon in self.add_ons)
        self.total_amount = (self.flight_amount or 0) + addons_total

    def before_submit(self):
        """Prevent submission unless the ticket status is 'Boarded'."""
        if self.status != "Boarded":
            frappe.throw("You can only submit a ticket when its status is 'Boarded'.")

    def before_insert(self):
        """Assign a random seat like '23B' or '91E' before saving a new ticket."""
        number = random.randint(1, 99)  # random integer between 1 and 99
        letter = random.choice(list("ABCDE"))  # random letter from A–E
        self.seat = f"{number}{letter}"

    def check_airplane_capacity(self):
        """
        Prevent creating new tickets if airplane capacity is exceeded.
        Checks how many tickets already exist for this flight and compares
        with the linked airplane's capacity.
        """
        if not self.flight:
            return

        # Get flight and airplane details
        flight_doc = frappe.get_doc("Airplane Flight", self.flight)
        if not flight_doc.airplane:
            return

        airplane_doc = frappe.get_doc("Airplane", flight_doc.airplane)
        capacity = airplane_doc.capacity or 0

        # Count how many tickets already exist for this flight
        existing_tickets = frappe.db.count("Airplane Ticket", {"flight": self.flight})

        # If creating a new ticket exceeds capacity → block creation
        if existing_tickets >= capacity:
            frappe.throw(
                f"Cannot create new ticket. Airplane '{airplane_doc.model}' is full "
                f"(capacity: {capacity})."
            )
