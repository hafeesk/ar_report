import frappe
from frappe import _
from frappe.utils import getdate

from erpnext.accounts.report.accounts_receivable.accounts_receivable import (
	ReceivablePayableReport,
)


def execute(filters=None):
	filters = frappe._dict(filters or {})
	filters.party_type = filters.get("party_type") or "Customer"

	if filters.get("from_date") and getdate(filters.from_date) > getdate(filters.report_date):
		frappe.throw(_("From Date cannot be after To Date"))

	args = {
		"account_type": "Receivable",
		"naming_by": ["Selling Settings", "cust_master_name"],
	}
	return DateRangeReceivableReport(filters).run(args)


class DateRangeReceivableReport(ReceivablePayableReport):
	"""Standard AR (outstanding as on To Date), limited to invoices posted on/after From Date."""

	def build_data(self):
		from_date = self.filters.get("from_date")
		if from_date:
			from_date = getdate(from_date)
			self.voucher_balance = {
				key: row
				for key, row in self.voucher_balance.items()
				if row.get("posting_date") and getdate(row.posting_date) >= from_date
			}
		return super().build_data()
