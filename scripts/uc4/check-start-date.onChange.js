function onChange(control, oldValue, newValue, isLoading) {
    if (isLoading || newValue === '') {
        return;
    }
    g_form.hideFieldMsg('start_date', true);
    // Works for the default yyyy-MM-dd date format.
    var parts = newValue.split('-');
    var start = new Date(parts[0], parts[1] - 1, parts[2]);
    var today = new Date();
    today.setHours(0, 0, 0, 0);
    var days = Math.round((start - today) / 86400000);
    if (days < 0) {
        g_form.setValue('start_date', '');
        g_form.showFieldMsg('start_date', 'The start date cannot be in the past.', 'error');
    } else if (days < 5) {
        g_form.showFieldMsg('start_date', 'Less than 5 days away. Equipment may arrive late.', 'info');
    }
}
