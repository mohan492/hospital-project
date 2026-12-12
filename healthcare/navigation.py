import frappe


WORKSPACES_TO_HIDE = ("Setup", "CRM", "Manufacturing", "Support")


def hide_unused_workspaces():
	for workspace in WORKSPACES_TO_HIDE:
		frappe.db.set_value("Workspace", workspace, "is_hidden", 1)
		frappe.db.set_value("Desktop Icon", workspace, "hidden", 1)

	frappe.db.set_value("Desktop Icon", "Healthcare", {"label": "Overview", "hidden": 1})
	frappe.db.set_value("Desktop Icon", "Marley Health", "label", "Healthcare")

	from frappe.desk.doctype.desktop_icon.desktop_icon import create_desktop_icons_from_workspace
	from frappe.desk.doctype.workspace_sidebar.workspace_sidebar import (
		create_workspace_sidebar_for_workspaces,
	)

	create_workspace_sidebar_for_workspaces()
	create_desktop_icons_from_workspace()
	frappe.cache.delete_key("desktop_icons")
	frappe.cache.delete_key("bootinfo")
	frappe.clear_cache()
