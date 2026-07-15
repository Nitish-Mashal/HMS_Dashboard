import frappe


@frappe.whitelist()
def get_revenue_by_category():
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

        revenue = frappe.db.sql("""
            SELECT IFNULL(SUM(sii.amount), 0)
            FROM `tabSales Invoice Item` sii
            INNER JOIN `tabSales Invoice` si
                ON si.name = sii.parent
            WHERE
                si.docstatus = 1
                AND si.status != 'Cancelled'
                AND sii.item_group = %s
        """, (category,))[0][0]

        labels.append(category)
        series.append(float(revenue))

    return {
        "labels": labels,
        "series": series
    }