function onSubmit() {
    var value = g_form.getValue('app_access');
    var rows = value ? JSON.parse(value) : [];
    var seen = {};
    for (var i = 0; i < rows.length; i++) {
        if (seen[rows[i].application]) {
            g_form.addErrorMessage('Each application can appear only once.');
            return false;
        }
        seen[rows[i].application] = true;
    }
    return true;
}
