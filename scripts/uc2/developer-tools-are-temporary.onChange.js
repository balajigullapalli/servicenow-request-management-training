function onChange(control, oldValue, newValue, isLoading) {
    if (isLoading || newValue === '') {
        return;
    }
    g_form.hideFieldMsg('access_type', true);
    if (newValue == 'developer_tool') {
        g_form.setValue('access_type', 'temporary');
        g_form.showFieldMsg('access_type', 'Developer tools need an end date.', 'info');
    }
}
