import frappe
from frappe.utils import getdate


@frappe.whitelist()
def get_top_doctors(from_date=None, to_date=None):
    """
    Returns the Top 5 Healthcare Practitioners marked as Top Doctors
    ordered by the custom_order_by field, along with their OPD visit count.
    """

    filters = "hp.custom_top_doctor = 1"
    params = []

    if from_date and to_date:
        from_date = getdate(from_date)
        to_date = getdate(to_date)

        if from_date > to_date:
            from_date, to_date = to_date, from_date

        filters += " AND DATE(pa.appointment_date) BETWEEN %s AND %s"
        params.extend([from_date, to_date])

    doctors = frappe.db.sql(f"""
        SELECT
            hp.name,
            hp.practitioner_name,
            COUNT(pa.name) AS value,
            hp.custom_order_by
        FROM `tabHealthcare Practitioner` hp
        LEFT JOIN `tabPatient Appointment` pa
            ON pa.practitioner = hp.name
            AND pa.status != 'Cancelled'
        WHERE
            {filters}
        GROUP BY
            hp.name,
            hp.practitioner_name,
            hp.custom_order_by
        ORDER BY
            hp.custom_order_by ASC
        LIMIT 5
    """, params, as_dict=True)

    return doctors