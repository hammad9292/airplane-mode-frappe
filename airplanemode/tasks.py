import frappe
from frappe.utils import nowdate

def send_monthly_rent_reminders():
    """Send rent reminder emails to tenants who haven't paid for the current month."""

    # Fetch settings from single DocType 'Shop Settings'
    settings = frappe.get_single("Shop Settings")

    if not settings.enable_rent_reminders:
        frappe.logger().info("Rent reminders disabled in Shop Settings.")
        return 

    today = nowdate()

    # Find tenants who haven't paid this month's rent
    unpaid_tenants = frappe.get_all(
        "Shop Tenant",
        filters={"monthly_rent_paid": 0},  # Adjust this based on your Rent Payment logic
        fields=["tenant_name", "email", "shop"]
    )

    for tenant in unpaid_tenants:
        message = f"Dear {tenant.tenant_name},\n\nYour rent for {today[:7]} is still pending. Please make the payment soon."

        frappe.sendmail(
            recipients=[tenant.email],
            subject="Monthly Rent Reminder",
            message=message
        )

    frappe.logger().info(f"Sent rent reminders to {len(unpaid_tenants)} tenants.")
