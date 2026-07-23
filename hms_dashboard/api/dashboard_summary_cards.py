import frappe
from frappe.utils import getdate, today


# ==========================================================
# Helper Functions
# ==========================================================

def get_previous_month(current_month, current_year):
    if current_month == 1:
        return 12, current_year - 1
    return current_month - 1, current_year


def calculate_growth(current, previous):
    if previous == 0:
        growth = 100 if current > 0 else 0
    else:
        growth = round(((current - previous) / previous) * 100, 1)

    return abs(growth), growth >= 0


# ==========================================================
# Dashboard Summary Cards API
# ==========================================================

@frappe.whitelist()
def get_dashboard_summary_cards(from_date=None, to_date=None):

    current_date = getdate(today())

    current_month = current_date.month
    current_year = current_date.year

    previous_month, previous_year = get_previous_month(
        current_month,
        current_year
    )

    comparison = f"vs {current_date.replace(month=previous_month).strftime('%b')} {previous_year}"

    cards = []

    # ==========================================================
    # New Patients
    # ==========================================================

    if from_date and to_date:
        from_date = getdate(from_date)
        to_date = getdate(to_date)

        if from_date > to_date:
            from_date, to_date = to_date, from_date

        current_year_patients = frappe.db.sql(f"""
            SELECT COUNT(name)
            FROM `tabPatient`
            WHERE DATE(creation) BETWEEN %s AND %s
        """, (from_date, to_date))[0][0]

        current_month_patients = current_year_patients
        previous_month_patients = 0
    else:
        current_year_patients = frappe.db.sql("""
            SELECT COUNT(name)
            FROM `tabPatient`
            WHERE YEAR(creation)=%s
        """, (current_year,))[0][0]

        current_month_patients = frappe.db.sql("""
            SELECT COUNT(name)
            FROM `tabPatient`
            WHERE
                MONTH(creation)=%s
                AND YEAR(creation)=%s
        """, (current_month, current_year))[0][0]

        previous_month_patients = frappe.db.sql("""
            SELECT COUNT(name)
            FROM `tabPatient`
            WHERE
                MONTH(creation)=%s
                AND YEAR(creation)=%s
        """, (previous_month, previous_year))[0][0]

    growth, positive = calculate_growth(
        current_month_patients,
        previous_month_patients
    )

    cards.append({
        "title": "New Patients",
        "value": current_year_patients,
        "growth": growth,
        "positive": positive,
        "comparison": comparison
    })

    # ==========================================================
    # Lab Tests
    # ==========================================================

    if from_date and to_date:
        current_year_lab = frappe.db.sql(f"""
            SELECT COUNT(name)
            FROM `tabLab Test`
            WHERE DATE(creation) BETWEEN %s AND %s
        """, (from_date, to_date))[0][0]

        current_month_lab = current_year_lab
        previous_month_lab = 0
    else:
        current_year_lab = frappe.db.sql("""
            SELECT COUNT(name)
            FROM `tabLab Test`
            WHERE YEAR(creation)=%s
        """, (current_year,))[0][0]

        current_month_lab = frappe.db.sql("""
            SELECT COUNT(name)
            FROM `tabLab Test`
            WHERE
                MONTH(creation)=%s
                AND YEAR(creation)=%s
        """, (current_month, current_year))[0][0]

        previous_month_lab = frappe.db.sql("""
            SELECT COUNT(name)
            FROM `tabLab Test`
            WHERE
                MONTH(creation)=%s
                AND YEAR(creation)=%s
        """, (previous_month, previous_year))[0][0]

    growth, positive = calculate_growth(
        current_month_lab,
        previous_month_lab
    )

    cards.append({
        "title": "Lab Tests",
        "value": current_year_lab,
        "growth": growth,
        "positive": positive,
        "comparison": comparison
    })

    # ==========================================================
    # Pharmacy Sales (Drug Item Group Only)
    # ==========================================================

    if from_date and to_date:
        current_year_sales = frappe.db.sql("""
            SELECT IFNULL(SUM(sii.amount), 0)
            FROM `tabSales Invoice Item` sii
            INNER JOIN `tabSales Invoice` si
                ON si.name = sii.parent
            WHERE
                si.docstatus = 1
                AND si.status = 'Paid'
                AND sii.item_group = 'Drug'
                AND DATE(si.posting_date) BETWEEN %s AND %s
        """, (from_date, to_date))[0][0]

        current_month_sales = current_year_sales
        previous_month_sales = 0

    else:
        current_year_sales = frappe.db.sql("""
            SELECT IFNULL(SUM(sii.amount), 0)
            FROM `tabSales Invoice Item` sii
            INNER JOIN `tabSales Invoice` si
                ON si.name = sii.parent
            WHERE
                si.docstatus = 1
                AND si.status = 'Paid'
                AND sii.item_group = 'Drug'
                AND YEAR(si.posting_date) = %s
        """, (current_year,))[0][0]

        current_month_sales = frappe.db.sql("""
            SELECT IFNULL(SUM(sii.amount), 0)
            FROM `tabSales Invoice Item` sii
            INNER JOIN `tabSales Invoice` si
                ON si.name = sii.parent
            WHERE
                si.docstatus = 1
                AND si.status = 'Paid'
                AND sii.item_group = 'Drug'
                AND MONTH(si.posting_date) = %s
                AND YEAR(si.posting_date) = %s
        """, (current_month, current_year))[0][0]

        previous_month_sales = frappe.db.sql("""
            SELECT IFNULL(SUM(sii.amount), 0)
            FROM `tabSales Invoice Item` sii
            INNER JOIN `tabSales Invoice` si
                ON si.name = sii.parent
            WHERE
                si.docstatus = 1
                AND si.status = 'Paid'
                AND sii.item_group = 'Drug'
                AND MONTH(si.posting_date) = %s
                AND YEAR(si.posting_date) = %s
        """, (previous_month, previous_year))[0][0]

    growth, positive = calculate_growth(
        current_month_sales,
        previous_month_sales
    )

    cards.append({
        "title": "Pharmacy Sales",
        "value": f"₹ {current_year_sales:,.2f}",
        "growth": growth,
        "positive": positive,
        "comparison": comparison
    })

    # ==========================================================
    # Pending Dues
    # ==========================================================

    if from_date and to_date:
        current_year_due = frappe.db.sql(f"""
            SELECT IFNULL(SUM(outstanding_amount),0)
            FROM `tabSales Invoice`
            WHERE
                status IN ('Overdue','Unpaid')
                AND DATE(posting_date) BETWEEN %s AND %s
        """, (from_date, to_date))[0][0]

        current_month_due = current_year_due
        previous_month_due = 0
    else:
        current_year_due = frappe.db.sql("""
            SELECT IFNULL(SUM(outstanding_amount),0)
            FROM `tabSales Invoice`
            WHERE
                status IN ('Overdue','Unpaid')
                AND YEAR(posting_date)=%s
        """, (current_year,))[0][0]

        current_month_due = frappe.db.sql("""
            SELECT IFNULL(SUM(outstanding_amount),0)
            FROM `tabSales Invoice`
            WHERE
                status IN ('Overdue','Unpaid')
                AND MONTH(posting_date)=%s
                AND YEAR(posting_date)=%s
        """, (current_month, current_year))[0][0]

        previous_month_due = frappe.db.sql("""
            SELECT IFNULL(SUM(outstanding_amount),0)
            FROM `tabSales Invoice`
            WHERE
                status IN ('Overdue','Unpaid')
                AND MONTH(posting_date)=%s
                AND YEAR(posting_date)=%s
        """, (previous_month, previous_year))[0][0]

    growth, positive = calculate_growth(
        current_month_due,
        previous_month_due
    )

    cards.append({
        "title": "Pending Dues",
        "value": f"₹ {current_year_due:,.2f}",
        "growth": growth,
        "positive": positive,
        "comparison": comparison
    })

    return cards