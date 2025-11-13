import frappe

def get_context(context):
    # Get shop name from query parameter
    shop_name = frappe.form_dict.get("shop")

    if not shop_name:
        context.shop = None
        context.title = "Shop Not Found"
        return

    try:
        shop_doc = frappe.get_doc("Shop", shop_name)
    except frappe.DoesNotExistError:
        context.shop = None
        context.title = "Shop Not Found"
        return

    context.shop = shop_doc
    context.title = f"Shop {shop_doc.shop_number}" if shop_doc else "Shop Not Found"
