    buildOnboardingPlan: function(ritmId) {
        var ritm = new GlideRecord('sc_req_item');
        if (!ritm.get(ritmId)) {
            throw new Error('Requested item not found: ' + ritmId);
        }
        var rows = this.parseRows(ritm.variables.app_access);
        var needsSecurity = false;
        var lines = [];
        for (var i = 0; i < rows.length; i++) {
            if (rows[i].access_level == 'admin') {
                needsSecurity = true;
            }
            lines.push(rows[i].application + ' (' + rows[i].access_level + ')');
        }
        return {
            starterName: ritm.variables.first_name + ' ' + ritm.variables.last_name,
            groupName: this.getItGroupName(String(ritm.variables.office)),
            appCount: rows.length,
            appSummary: lines.join('\n'),
            needsSecurity: needsSecurity
        };
    },
