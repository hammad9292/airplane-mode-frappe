// Copyright (c) 2025, Hammad and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airplane Ticket", {
    refresh(frm) {
        frm.add_custom_button("Assign Seat", function() {
            // Create the dialog
            let d = new frappe.ui.Dialog({
                title: "Assign Seat",
                fields: [
                    {
                        label: "Seat Number",
                        fieldname: "seat_number",
                        fieldtype: "Data",
                        reqd: 1
                    }
                ],
                primary_action_label: "Assign",
                primary_action(values) {
                    // Set the value to the existing Seat field
                    frm.set_value("seat", values.seat_number);

                    // Hide the dialog
                    d.hide();
                }
            });

            // Show the dialog
            d.show();
        });
    },
});

