# AR Report
Adds the script report "Accounts Receivable Date Range" (ERPNext v16).
It shows invoices posted between From Date and To Date, with outstanding as on To Date.

    bench get-app /path/to/ar_report
    bench --site yoursite install-app ar_report
    bench --site yoursite migrate && bench build --app ar_report
