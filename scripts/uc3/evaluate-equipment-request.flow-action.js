(function execute(inputs, outputs) {
    var result = new global.NovaCatalogUtils().evaluateEquipment(inputs.ritm_id);
    outputs.total = result.total;
    outputs.needs_finance = result.needsFinance;
    outputs.group_name = result.groupName;
    outputs.summary = result.summary;
})(inputs, outputs);
