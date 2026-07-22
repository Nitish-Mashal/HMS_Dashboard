import frappe
from frappe.utils import getdate


@frappe.whitelist()
def get_revenue_by_category(from_date=None, to_date=None):
    """
    Returns revenue grouped by Item Group for dashboard donut chart.
    """

    categories = [
        "Consultation",
        "Laboratory",
        "Drug",
        "Inpatient"
    ]

    labels = []
    series = []

    for category in categories:
        date_filter = ""
        params = [category]

        if from_date and to_date:
            from_date = getdate(from_date)
            to_date = getdate(to_date)

            if from_date > to_date:
                from_date, to_date = to_date, from_date

            date_filter = " AND DATE(si.posting_date) BETWEEN %s AND %s"
            params = [category, from_date, to_date]

        revenue = frappe.db.sql(f"""
            SELECT IFNULL(SUM(sii.amount), 0)
            FROM `tabSales Invoice Item` sii
            INNER JOIN `tabSales Invoice` si
                ON si.name = sii.parent
            WHERE
                si.docstatus = 1
                AND si.status != 'Cancelled'
                AND sii.item_group = %s
                {date_filter}
        """, tuple(params))[0][0]

        labels.append(category)
        series.append(float(revenue))

    return {
        "labels": labels,
        "series": series
    }