function onSubmit() {
    var reason = g_form.getValue('business_reason').trim();
    if (reason.length < 20) {
        g_form.addErrorMessage('Business reason must be at least 20 characters.');
        return false;
    }
    return true;
}
