import frappe
from frappe.utils import getdate, today


def calculate_growth(current, previous):
    if previous == 0:
        growth = 100 if current else 0
    else:
        growth = round(((current - previous) / previous) * 100, 1)

    return abs(growth), growth >= 0


@frappe.whitelist()
def get_dashboard_stats_cards():

    current_date = getdate(today())

    current_month = current_date.month
    current_year = current_date.year

    if current_month == 1:
        previous_month = 12
        previous_year = current_year - 1
    else:
        previous_month = current_month - 1
        previous_year = current_year

    comparison = f"vs {current_date.replace(month=previous_month).strftime('%b')} {previous_year}"

    cards = []

    # ==========================================================
    # Total OPD Visits
    # ==========================================================

    current_year_total = frappe.db.sql("""
        SELECT COUNT(name)
        FROM `tabPatient Appointment`
        WHERE
            status != 'Cancelled'
            AND YEAR(appointment_date)=%s
    """, (current_year,))[0][0]

    current_month_total = frappe.db.sql("""
        SELECT COUNT(name)
        FROM `tabPatient Appointment`
        WHERE
            status != 'Cancelled'
            AND MONTH(appointment_date)=%s
            AND YEAR(appointment_date)=%s
    """, (current_month, current_year))[0][0]

    previous_month_total = frappe.db.sql("""
        SELECT COUNT(name)
        FROM `tabPatient Appointment`
        WHERE
            status != 'Cancelled'
            AND MONTH(appointment_date)=%s
            AND YEAR(appointment_date)=%s
    """, (previous_month, previous_year))[0][0]

    growth, positive = calculate_growth(
        current_month_total,
        previous_month_total
    )

    cards.append({
        "title": "Total OPD Visits",
        "value": current_year_total,
        "growth": growth,
        "is_positive": positive,
        "comparison": comparison
    })

    # ==========================================================
    # Total IPD Admissions
    # ==========================================================

    current_year_total = frappe.db.sql("""
        SELECT COUNT(name)
        FROM `tabPatient`
        WHERE
            inpatient_status='Admitted'
            AND YEAR(modified)=%s
    """, (current_year,))[0][0]

    current_month_total = frappe.db.sql("""
        SELECT COUNT(name)
        FROM `tabPatient`
        WHERE
            inpatient_status='Admitted'
            AND MONTH(modified)=%s
            AND YEAR(modified)=%s
    """, (current_month, current_year))[0][0]

    previous_month_total = frappe.db.sql("""
        SELECT COUNT(name)
        FROM `tabPatient`
        WHERE
            inpatient_status='Admitted'
            AND MONTH(modified)=%s
            AND YEAR(modified)=%s
    """, (previous_month, previous_year))[0][0]

    growth, positive = calculate_growth(
        current_month_total,
        previous_month_total
    )

    cards.append({
        "title": "Total IPD Admissions",
        "value": current_year_total,
        "growth": growth,
        "is_positive": positive,
        "comparison": comparison
    })


    # ==========================================================
    # Total Revenue
    # ==========================================================
    # # Sum of grand_total for the current year.
    # ==========================================================

    current_year_total = frappe.db.sql("""
        SELECT IFNULL(SUM(grand_total),0)
        FROM `tabSales Invoice`
        WHERE
            docstatus = 1
            AND status != 'Cancelled'
            AND YEAR(posting_date)=%s
    """, (current_year,))[0][0]

    current_month_total = frappe.db.sql("""
        SELECT IFNULL(SUM(grand_total),0)
        FROM `tabSales Invoice`
        WHERE
            docstatus = 1
            AND status != 'Cancelled'
            AND MONTH(posting_date)=%s
            AND YEAR(posting_date)=%s
    """, (current_month, current_year))[0][0]

    previous_month_total = frappe.db.sql("""
        SELECT IFNULL(SUM(grand_total),0)
        FROM `tabSales Invoice`
        WHERE
            docstatus = 1
            AND status != 'Cancelled'
            AND MONTH(posting_date)=%s
            AND YEAR(posting_date)=%s
    """, (previous_month, previous_year))[0][0]

    growth, positive = calculate_growth(
        current_month_total,
        previous_month_total
    )

    cards.append({
        "title": "Total Revenue",
        "value": f"₹ {current_year_total:,.2f}",
        "growth": growth,
        "is_positive": positive,
        "comparison": comparison
    })


    # ==========================================================
    # Average Bill Value
    # ==========================================================
    # Formula: Average Bill Value = Total Sales Amount / Number of Submitted Sales Invoices
    # ==========================================================

    current_year_avg = frappe.db.sql("""
        SELECT IFNULL(AVG(grand_total),0)
        FROM `tabSales Invoice`
        WHERE
            docstatus = 1
            AND status != 'Cancelled'
            AND YEAR(posting_date)=%s
    """, (current_year,))[0][0]

    current_month_avg = frappe.db.sql("""
        SELECT IFNULL(AVG(grand_total),0)
        FROM `tabSales Invoice`
        WHERE
            docstatus = 1
            AND status != 'Cancelled'
            AND MONTH(posting_date)=%s
            AND YEAR(posting_date)=%s
    """, (current_month, current_year))[0][0]

    previous_month_avg = frappe.db.sql("""
        SELECT IFNULL(AVG(grand_total),0)
        FROM `tabSales Invoice`
        WHERE
            docstatus = 1
            AND status != 'Cancelled'
            AND MONTH(posting_date)=%s
            AND YEAR(posting_date)=%s
    """, (previous_month, previous_year))[0][0]

    growth, positive = calculate_growth(
        current_month_avg,
        previous_month_avg
    )

    cards.append({
        "title": "Average Bill Value",
        "value": f"₹ {current_year_avg:,.2f}",
        "growth": growth,
        "is_positive": positive,
        "comparison": comparison
    })

    return cards