# your_app/overrides/pos.py
#
# hooks.py:
# override_whitelisted_methods = {
#     "erpnext.selling.page.point_of_sale.point_of_sale.get_items":
#         "your_app.overrides.pos.get_items"
# }

import inspect

import frappe
from frappe.utils.nestedset import get_ancestors_of
from erpnext.selling.page.point_of_sale.point_of_sale import get_items as _get_items

USE_ITEM_IMAGE_AS_FALLBACK = True  # False = always blank if group has no image


@frappe.whitelist()
def get_items(*args, **kwargs):
	# Frappe passes form_dict (cmd, etc.) when **kwargs is accepted; keep only real params
	allowed = inspect.signature(_get_items).parameters
	kwargs = {k: v for k, v in kwargs.items() if k in allowed}
	res = _get_items(*args, **kwargs)
	items = (res or {}).get("items") or []
	if not items:
		return res

	codes = [d.get("item_code") for d in items]
	item_groups = dict(
		frappe.get_all("Item", filters={"name": ["in", codes]}, fields=["name", "item_group"], as_list=True)
	)

	cache = {}
	for d in items:
		group = item_groups.get(d.get("item_code"))
		img = _group_image(group, cache) if group else None
		if img or not USE_ITEM_IMAGE_AS_FALLBACK:
			d["item_image"] = img
	return res


def _group_image(group, cache):
	"""Item Group image, inherited from nearest parent group if empty."""
	if group in cache:
		return cache[group]
	img = frappe.get_cached_value("Item Group", group, "image")
	if not img:
		for parent in get_ancestors_of("Item Group", group):  # nearest first
			img = frappe.get_cached_value("Item Group", parent, "image")
			if img:
				break
	cache[group] = img
	return img
