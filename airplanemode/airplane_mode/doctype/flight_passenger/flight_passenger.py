# Copyright (c) 2025, Hammad and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class FlightPassenger(Document):

	def before_save(self):
		#Set full_name automatically before saving.
		first = self.first_name or ""
		last = self.last_name or ""
		self.full_name = f"{first} {last}".strip()


