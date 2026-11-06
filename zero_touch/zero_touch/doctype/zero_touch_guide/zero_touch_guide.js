// Readers see the article as a clean page. Administrators can switch to the Markdown source.
frappe.ui.form.on("Zero Touch Guide", {
	refresh(frm) {
		// Each article opens for reading; a new one opens for writing.
		show(frm, frm.is_new());
		add_toggle(frm);
	},
});

function add_toggle(frm) {
	if (frm.is_new() || !(frm.perm[0] && frm.perm[0].write)) return;
	const label = frm.zt_editing ? __("Show article") : __("Edit article");
	frm.add_custom_button(label, () => {
		// Switch in place: a form refresh would put the reading view straight back.
		frm.remove_custom_button(label);
		show(frm, !frm.zt_editing);
		add_toggle(frm);
	});
}

function show(frm, editing) {
	frm.zt_editing = editing;
	for (const field of ["title", "summary", "sort_order", "content"]) {
		frm.toggle_display(field, editing);
	}
	frm.toggle_display("article", !editing);
	if (!editing) {
		const h = frappe.utils.escape_html;
		frm.get_field("article").$wrapper.html(
			`<style>.zt-article{max-width:760px;font-size:15px;line-height:1.7}.zt-article h2{font-size:20px;margin-top:24px}.zt-article table{width:100%;border-collapse:collapse;margin:12px 0}.zt-article th,.zt-article td{padding:8px 10px;border:1px solid var(--border-color);text-align:start;vertical-align:top}</style><div class="zt-article"><p class="text-muted">${h(frm.doc.summary || "")}</p>${frappe.markdown(frm.doc.content || "")}</div>`
		);
	}
}
