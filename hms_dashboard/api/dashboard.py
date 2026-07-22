import frappe

@frappe.whitelist()
def get_logged_in_user():
    user = frappe.session.user

    if user == "Guest":
        return {}

    return frappe.get_value(
        "User",
        user,
        ["first_name"],
        as_dict=True
    )