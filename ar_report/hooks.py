app_name = "ar_report"
app_title = "AR Report"
app_publisher = "Hafees Kazhunkil"
app_description = "Accounts Receivable report with From/To date filters"
app_email = "admin@example.com"
app_license = "mit"
required_apps = ["erpnext"]

override_whitelisted_methods = {
    "erpnext.selling.page.point_of_sale.point_of_sale.get_items":
        "ar_report.overrides.pos.get_items"
}
