function onChange(control, oldValue, newValue, isLoading) {
    if (isLoading) {
        return;
    }
    if (!newValue) {
        g_form.setValue('unit_price', '');
        g_form.setValue('line_total', '');
        return;
    }
    var ga = new GlideAjax('NovaCatalogAjax');
    ga.addParam('sysparm_name', 'getUnitPrice');
    ga.addParam('sysparm_item', newValue);
    ga.getXMLAnswer(function(answer) {
        var price = parseInt(answer, 10) || 0;
        var quantity = parseInt(g_form.getValue('quantity'), 10) || 0;
        g_form.setValue('unit_price', String(price));
        g_form.setValue('line_total', String(price * quantity));
    });
}
