var NovaCatalogUtils = Class.create();
NovaCatalogUtils.prototype = {
    initialize: function() {
        this.PRICES = { laptop: 1500, monitor: 350, dock: 200, headset: 90 };
        this.FINANCE_LIMIT = 3000;
        this.IT_GROUPS = {
            sydney: 'Nova IT Sydney',
            bengaluru: 'Nova IT Bengaluru'
        };
    },

    getUnitPrice: function(item) {
        return this.PRICES[item] || 0;
    },

    getUserDetails: function(userId) {
        var details = { found: false, department: '', manager: '' };
        var user = new GlideRecord('sys_user');
        if (userId && user.get(userId)) {
            details.found = true;
            details.department = user.getDisplayValue('department');
            details.manager = user.getDisplayValue('manager');
        }
        return details;
    },

    getItGroupName: function(office) {
        return this.IT_GROUPS[office] || '';
    },

    parseRows: function(value) {
        var text = String(value || '');
        return text ? JSON.parse(text) : [];
    },

    evaluateEquipment: function(ritmId) {
        var ritm = new GlideRecord('sc_req_item');
        if (!ritm.get(ritmId)) {
            throw new Error('Requested item not found: ' + ritmId);
        }
        var rows = this.parseRows(ritm.variables.equipment_list);
        var total = 0;
        var lines = [];
        for (var i = 0; i < rows.length; i++) {
            var quantity = parseInt(rows[i].quantity, 10) || 0;
            var lineTotal = quantity * this.getUnitPrice(rows[i].item);
            total += lineTotal;
            lines.push(quantity + ' x ' + rows[i].item + ' = ' + lineTotal);
        }
        return {
            total: total,
            needsFinance: total > this.FINANCE_LIMIT,
            groupName: this.getItGroupName(String(ritm.variables.delivery_office)),
            summary: lines.join('\n')
        };
    },

    type: 'NovaCatalogUtils'
};
