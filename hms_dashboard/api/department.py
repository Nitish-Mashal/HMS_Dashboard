import frappe
from frappe.utils import getdate


@frappe.whitelist()
def get_department_wise_opd(from_date=None, to_date=None):
    """
    Returns the top 6 departments by OPD visits.
    Remaining departments are grouped as 'Others'.
    """

    departments = frappe.get_all(
        "Medical Department",
        fields=["name"],
        order_by="name asc"
    )

    date_condition = ""
    params = []

    if from_date and to_date:
        from_date = getdate(from_date)
        to_date = getdate(to_date)

        if from_date > to_date:
            from_date, to_date = to_date, from_date

        date_condition = " AND DATE(appointment_date) BETWEEN %s AND %s"
        params = [from_date, to_date]

    rows = frappe.db.sql(f"""
        SELECT department, COUNT(name) AS count
        FROM `tabPatient Appointment`
        WHERE status != 'Cancelled'
            AND department IS NOT NULL
            AND department != ''
            {date_condition}
        GROUP BY department
    """, params, as_dict=True)

    department_counts = []
    department_map = {row.department: row.count for row in rows if row.department}

    for dept in departments:
        department_counts.append({
            "department": dept.name,
            "count": department_map.get(dept.name, 0)
        })

    department_counts.sort(key=lambda x: x["count"], reverse=True)

    labels = []
    values = []

    for row in department_counts[:6]:
        labels.append(row["department"])
        values.append(row["count"])

    if len(department_counts) > 6:
        others_count = sum(row["count"] for row in department_counts[6:])

        if others_count > 0:
            labels.append("Others")
            values.append(others_count)

    return {
        "labels": labels,
        "values": values
    }