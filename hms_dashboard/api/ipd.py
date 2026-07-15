import frappe


@frappe.whitelist()
def get_ipd_occupancy():
    """
    Returns IPD bed occupancy.
    """

    # Occupied beds (currently admitted patients)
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