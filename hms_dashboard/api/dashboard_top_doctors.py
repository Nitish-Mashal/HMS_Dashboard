import frappe


@frappe.whitelist()
def get_top_doctors():
    """
    Returns Healthcare Practitioners marked as Top Doctors
    along with their OPD visit count.
    """

    doctors = frappe.db.sql("""
        SELECT
            hp.name,
            hp.practitioner_name,
            COUNT(pa.name) AS value
        FROM `tabHealthcare Practitioner` hp
        LEFT JOIN `tabPatient Appointment` pa
            ON pa.practitioner = hp.name
            AND pa.status != 'Cancelled'
        WHERE
            hp.custom_top_doctor = 1
        GROUP BY hp.name, hp.practitioner_name
        ORDER BY value DESC
    """, as_dict=True)

    return doctors