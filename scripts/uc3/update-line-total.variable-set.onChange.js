function onChange(control, oldValue, newValue, isLoading) {
    if (isLoading || newValue === '') {
        return;
    }
    if (!/^([1-9]|10)$/.test(newValue)) {
        g_form.setValue('quantity', '');
        g_form.setValue('line_total', '');
        g_form.showFieldMsg('quantity', 'Enter a whole number from 1 to 10.', 'error');
        return;
    }
    g_form.hideFieldMsg('quantity', true);
    var price = parseInt(g_form.getValue('unit_price'), 10) || 0;
    g_form.setValue('line_total', String(price * parseInt(newValue, 10)));
}
