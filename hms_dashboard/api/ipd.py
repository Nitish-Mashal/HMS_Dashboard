import frappe
from frappe.utils import getdate


@frappe.whitelist()
def get_ipd_occupancy(from_date=None, to_date=None):
    """
    Returns IPD bed occupancy.
    """

    if from_date and to_date:
        from_date = getdate(from_date)
        to_date = getdate(to_date)

        if from_date > to_date:
            from_date, to_date = to_date, from_date

        occupied = frappe.db.sql("""
            SELECT COUNT(name)
            FROM `tabPatient`
            WHERE inpatient_status = 'Admitted'
              AND DATE(modified) BETWEEN %s AND %s
        """, (from_date, to_date))[0][0]
    else:
        occupied = frappe.db.count(
            "Patient",
            filters={
                "inpatient_status": "Admitted"
            }
        )

    # Total beds
    total = frappe.db.count("Healthcare Service Unit", {
        "is_group": 0,
        "inpatient_occupancy": 1
    })

    percentage = 0

    if total:
        percentage = round((occupied / total) * 100)

    return {
        "occupied": occupied,
        "total": total,
        "percentage": percentage
    }