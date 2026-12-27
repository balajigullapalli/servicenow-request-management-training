function onChange(control, oldValue, newValue, isLoading) {
    if (isLoading || newValue === '') {
        return;
    }
    g_form.hideFieldMsg('end_date', true);
    // Works for the default yyyy-MM-dd date format.
    var parts = newValue.split('-');
    var chosen = new Date(parts[0], parts[1] - 1, parts[2]);
    var today = new Date();
    today.setHours(0, 0, 0, 0);
    if (chosen <= today) {
        g_form.setValue('end_date', '');
        g_form.showFieldMsg('end_date', 'Pick a date after today.', 'error');
    }
}
