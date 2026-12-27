var NovaCatalogAjax = Class.create();
NovaCatalogAjax.prototype = Object.extendsObject(global.AbstractAjaxProcessor, {

    getUserDetails: function() {
        var userId = this.getParameter('sysparm_user_id');
        return JSON.stringify(new NovaCatalogUtils().getUserDetails(userId));
    },

    getUnitPrice: function() {
        var item = this.getParameter('sysparm_item');
        return String(new NovaCatalogUtils().getUnitPrice(item));
    },

    type: 'NovaCatalogAjax'
});
