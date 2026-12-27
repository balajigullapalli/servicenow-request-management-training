function onSubmit() {
    var value = g_form.getValue('equipment_list');
    var rows = value ? JSON.parse(value) : [];
    if (rows.length === 0) {
        g_form.addErrorMessage('Add at least one piece of equipment.');
        return false;
    }
    var seen = {};
    var total = 0;
    for (var i = 0; i < rows.length; i++) {
        if (seen[rows[i].item]) {
            g_form.addErrorMessage('Each item can appear once. Increase its quantity instead.');
            return false;
        }
        seen[rows[i].item] = true;
        total += parseInt(rows[i].line_total, 10) || 0;
    }
    g_form.setValue('total_cost', String(total));
    return true;
}
