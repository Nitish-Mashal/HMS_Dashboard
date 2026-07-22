#***************************
#     Last 30 Days         *
#***************************
# import frappe
# from frappe import _

# @frappe.whitelist()
# def get_opd_visit_trend(days=30):

#     data = frappe.db.sql("""
#         SELECT
#             DATE(appointment_date) AS visit_date,
#             COUNT(name) AS total
#         FROM `tabPatient Appointment`
#         WHERE status != 'Cancelled'
#         AND appointment_date >= DATE_SUB(CURDATE(), INTERVAL %s DAY)
#         GROUP BY DATE(appointment_date)
#         ORDER BY visit_date
#     """, (days,), as_dict=True)

#     labels = []
#     values = []

#     for row in data:
#         labels.append(row.visit_date.strftime("%d %b"))
#         values.append(row.total)

#     return {
#         "labels": labels,
#         "values": values
#     }


#******************************
#   Date with 21 july 2026    *
#******************************
# import frappe

# @frappe.whitelist()
# def get_opd_visit_trend():

#     data = frappe.db.sql("""
#         SELECT
#             DATE(appointment_date) AS visit_date,
#             COUNT(name) AS total
#         FROM `tabPatient Appointment`
#         WHERE
#             status != 'Cancelled'
#         GROUP BY DATE(appointment_date)
#         ORDER BY visit_date
#     """, as_dict=True)

#     labels = []
#     values = []

#     for row in data:
#         labels.append(row.visit_date.strftime("%d %b %Y"))
#         values.append(row.total)

#     return {
#         "labels": labels,
#         "values": values
#     }


#******************************
#   Date with 21 july         *
#******************************
import frappe
from frappe.utils import nowdate, add_days, add_months, getdate


@frappe.whitelist()
def get_opd_visit_trend(filter="daily", from_date=None, to_date=None):

    conditions = ""
    params = []

    if from_date and to_date:
        from_date = getdate(from_date)
        to_date = getdate(to_date)

        if from_date > to_date:
            from_date, to_date = to_date, from_date

        conditions = "AND DATE(appointment_date) BETWEEN %s AND %s"
        params = [from_date, to_date]
    elif filter == "daily":
        conditions = f"AND appointment_date >= '{add_days(nowdate(), -29)}'"

    if filter == "daily":
        data = frappe.db.sql(f"""
            SELECT
                DATE(appointment_date) AS label,
                COUNT(name) AS total
            FROM `tabPatient Appointment`
            WHERE status != 'Cancelled'
            {conditions}
            GROUP BY DATE(appointment_date)
            ORDER BY label
        """, params, as_dict=True)

        labels = [d.label.strftime("%d %b") for d in data]
    elif filter == "weekly":
        data = frappe.db.sql(f"""
            SELECT
                YEAR(appointment_date) year,
                WEEK(appointment_date) week,
                MIN(DATE(appointment_date)) start_date,
                COUNT(name) total
            FROM `tabPatient Appointment`
            WHERE status!='Cancelled'
            {conditions}
            GROUP BY YEAR(appointment_date), WEEK(appointment_date)
            ORDER BY year, week
            LIMIT 12
        """, params, as_dict=True)

        labels = [f"W{d.week}" for d in data]
    elif filter == "monthly":
        data = frappe.db.sql(f"""
            SELECT
                DATE_FORMAT(appointment_date,'%b %Y') label,
                COUNT(name) total
            FROM `tabPatient Appointment`
            WHERE status!='Cancelled'
            {conditions}
            GROUP BY YEAR(appointment_date),MONTH(appointment_date)
            ORDER BY YEAR(appointment_date),MONTH(appointment_date)
            LIMIT 12
        """, params, as_dict=True)

        labels = [d.label for d in data]
    else:  # yearly
        data = frappe.db.sql(f"""
            SELECT
                YEAR(appointment_date) label,
                COUNT(name) total
            FROM `tabPatient Appointment`
            WHERE status!='Cancelled'
            {conditions}
            GROUP BY YEAR(appointment_date)
            ORDER BY YEAR(appointment_date)
        """, params, as_dict=True)

        labels = [str(d.label) for d in data]

    values = [d.total for d in data]

    return {
        "labels": labels,
        "values": values
    }