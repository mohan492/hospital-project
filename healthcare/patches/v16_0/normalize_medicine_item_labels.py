import frappe


OBSOLETE_MEDICINE_LABELS = [
	"Inpatient Record Item-item-label",
	"Inpatient Record Item-item_name-label",
	"Clinical Procedure Item-item-label",
	"Clinical Procedure Item-item_name-label",
	"Clinical Procedure Template-item-label",
	"Lab Test Template-item-label",
	"Therapy Type-item-label",
	"Therapy Type-item_name-label",
	"Therapy Plan Template-item-label",
	"Therapy Plan Template-item_name-label",
	"Observation Template-item-label",
	"Observation Template-item_name-label",
	"Observation Template Consumable-item-label",
	"Observation Template Consumable-item_name-label",
	"Observation Consumable-item-label",
	"Observation Consumable-item_name-label",
	"Healthcare Service Unit Type-item-label",
]

MEDICINE_LABELS = [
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


def execute():
	for name in OBSOLETE_MEDICINE_LABELS:
		if frappe.db.exists("Property Setter", name):
			frappe.delete_doc("Property Setter", name, ignore_permissions=True)

	for field in MEDICINE_LABELS:
		name = f"{field['doctype']}-{field['field_name']}-label"
		doc = frappe.db.exists("Property Setter", name)
		if doc:
			frappe.db.set_value("Property Setter", name, "value", field["value"])
			continue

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

	frappe.clear_cache()
