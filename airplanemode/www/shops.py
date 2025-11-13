import frappe

def get_context(context):
    """
    Provides context for /shops (list of available shops)
    """
    # Page title
    context.title = "Available Shops"

    # Get all available shops
    context.shops = frappe.get_all(
        "Shop",
        filters={"status": "Available"},
        fields=["name", "shop_number", "shop_type", "area"]
    )
