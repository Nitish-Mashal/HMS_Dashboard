import frappe


@frappe.whitelist()
def get_department_wise_opd():
    """
    Returns the top 6 departments by OPD visits.
    Remaining departments are grouped as 'Others'.
    """

    departments = frappe.get_all(
        "Medical Department",
        fields=["name"],
        order_by="name asc"
    )

    department_counts = []

    for dept in departments:

        count = frappe.db.count(
            "Patient Appointment",
            filters={
                "department": dept.name,
                "status": ["!=", "Cancelled"]
            }
        )

        department_counts.append({
            "department": dept.name,
            "count": count
        })

    # Sort by highest appointment count
    department_counts.sort(key=lambda x: x["count"], reverse=True)

    labels = []
    values = []

    # Top 6 departments
    for row in department_counts[:6]:
        labels.append(row["department"])
        values.append(row["count"])

    # Remaining departments
    if len(department_counts) > 6:
        others_count = sum(row["count"] for row in department_counts[6:])

        if others_count > 0:
            labels.append("Others")
            values.append(others_count)

    return {
        "labels": labels,
        "values": values
    }