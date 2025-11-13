// Copyright (c) 2025, Hammad and contributors
// For license information, please see license.txt

// Copyright (c) 2025, Hammad and contributors
// For license information, please see license.txt

console.log("✅ Airline form JS loaded!");

frappe.ui.form.on('Airline', {
    refresh(frm) {
        // Remove any existing button to avoid duplicates
        frm.remove_custom_button('Visit Website');

        // Add the button only if website exists
        if (frm.doc.website) {
            frm.add_custom_button(__('Visit Website'), function() {
                // Open website in a new tab
                window.open(frm.doc.website, '_blank');
            });
        }
    },
});

