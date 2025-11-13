import frappe

def get_context(context):
    """
    Handles /shop_lead?shop=<shop_name>
    """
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

    context.shop = {
        "name": shop_doc.name,
        "shop_number": shop_doc.shop_number,
        "shop_type": shop_doc.shop_type,
        "area": shop_doc.area,
        "status": shop_doc.status
    }

    context.title = f"Inquire / Lead for Shop {shop_doc.shop_number}"
