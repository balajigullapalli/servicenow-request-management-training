(function execute(inputs, outputs) {
    var plan = new global.NovaCatalogUtils().buildOnboardingPlan(inputs.ritm_id);
    outputs.starter_name = plan.starterName;
    outputs.group_name = plan.groupName;
    outputs.app_count = plan.appCount;
    outputs.app_summary = plan.appSummary;
    outputs.needs_security = plan.needsSecurity;
})(inputs, outputs);
