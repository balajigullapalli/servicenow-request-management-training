function onChange(control, oldValue, newValue, isLoading) {
    // No isLoading check: the logged-in user is pre-filled, so we want this to run on load too.
    if (!newValue) {
        g_form.setValue('department', '');
        g_form.setValue('manager_name', '');
        return;
    }
    var ga = new GlideAjax('NovaCatalogAjax');
    ga.addParam('sysparm_name', 'getUserDetails');
    ga.addParam('sysparm_user_id', newValue);
    ga.getXMLAnswer(function(answer) {
        if (!answer) {
            return;
        }
        var details = JSON.parse(answer);
        g_form.setValue('department', details.department);
        g_form.setValue('manager_name', details.manager);
    });
}
