import frappe


def execute():
	property_setters = [
		{
			"doctype": "Medication Linked Item",
			"field_name": "item",
			"value": "Medicine Item",
		},
		{
			"doctype": "Inpatient Medication Entry",
			"field_name": "item_code",
			"value": "Medicine",
		},
		{
			"doctype": "Inpatient Medication Entry Detail",
			"field_name": "drug_code",
			"value": "Medicine",
		},
		{
			"doctype": "Inpatient Medication Entry Detail",
			"field_name": "drug_name",
			"value": "Medicine Name",
		},
	]

	for field in property_setters:
		create_property_setter(field)

	frappe.clear_cache()


def create_property_setter(field):
	name = f"{field['doctype']}-{field['field_name']}-label"
	existing = frappe.db.exists("Property Setter", name)

	if existing:
		doc = frappe.get_doc("Property Setter", name)
		doc.value = field["value"]
		doc.save(ignore_permissions=True)
		return

	frappe.get_doc(
		{
			"doctype": "Property Setter",
			"name": name,
			"doc_type": field["doctype"],
			"field_name": field["field_name"],
			"property": "label",
			"value": field["value"],
			"property_type": "Text",
			"doctype_or_field": "DocField",
		}
	).insert(ignore_permissions=True)
