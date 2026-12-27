# ServiceNow Request Management step-by-step guide

This guide gives the build steps for the four use cases, one section each. The requirements, users, variables and acceptance tests are in the [use case sheet](use-cases.md), so keep both open side by side.

## How a request becomes work

| Record | Table | What it is |
| --- | --- | --- |
| Catalog item | sc\_cat\_item | The form a user fills in |
| Request (REQ) | sc\_request | The whole order, like a shopping basket |
| Requested item (RITM) | sc\_req\_item | One item in the order; holds the variables, and the flow runs on it |
| Catalog task (SCTASK) | sc\_task | One piece of work for one team |

One REQ can hold several RITMs, and one RITM can have several SCTASKs. The flow creates the approvals and the tasks.

## Set up once

1. Sign up at developer.servicenow.com and request a personal developer instance. Log in often, because inactive instances are taken back.
2. Log in as the `admin` user.
3. Open **System Update Sets > Local Update Sets**, select **New**, and name it `Nova Training`. Select **Submit and Make Current**.
4. Check that the application scope is **Global**. All scripts in this guide assume it.
5. Export the update set to XML after each use case. Users and groups are data, so an update set does not include them.

## Three habits to keep

- **Open tables fast.** Type the table name plus `.list` in the navigation filter, for example `sc_cat_item.list`, then press Enter. This guide uses that form because menu names differ between releases.
- **Test by impersonating.** Select your profile picture, then **Impersonate user**, and pick the test user. Admins can see and do more than normal users, so a test run as admin proves little.
- **End impersonation before building.** Select the profile picture, then **End impersonation**.

## Release differences

The steps follow the Zurich and Australia releases. Two labels are different on older ones:

| In this guide | On older releases |
| --- | --- |
| Workflow Studio | Flow Designer |
| Glide AJAX enabled | Client callable |

# Use case 1: office stationery request

By the end, Ben can order stationery from the portal and Farid can close the task. Take names and values from use case 1 in the [use case sheet](use-cases.md).

## Step 1: create the role and groups

1. Open `sys_user_role.list` and select **New**. Enter the name `nova_requester` and submit.
2. Open `sys_user_group.list` and select **New**. Enter the name `Nova Employees` and submit.
3. Open the group again. In the **Roles** related list, select **Edit**, move `nova_requester` to the right, and save.
4. Repeat for the other nine groups, adding the roles in the sheet.

Roles go on groups, not on users. When someone changes team, you change only their group.

## Step 2: create the users

1. Open `sys_user.list` and select **New**.
2. Create Asha Rao first, because she is everyone’s manager. Fill in **User ID**, **First name**, **Last name** and **Department**, then submit.
3. Create the other eleven users the same way, with **Manager** set to Asha Rao. No passwords are needed, because you will impersonate them.
4. Open each group. In the **Group Members** related list, select **Edit** and add its members from the sheet.

**Check:** open Ben Carter. His Roles related list shows `nova_requester`, inherited from the group.

## Step 3: create the catalog and categories

1. Open `sc_catalog.list` and select **New**. Enter the title `Nova Services`, tick **Active**, and submit.
2. Open `sc_category.list` and select **New**. Enter the title `Office Supplies`, set **Catalog** to Nova Services, tick **Active**, and submit.
3. Repeat for `IT Services` and `People Services`.

## Step 4: show the catalog in the portal

1. Open **Service Portal > Portals** and open the record whose URL suffix is `sp`.
2. In the **Catalogs** related list, select **Edit** (or **New**) and add Nova Services.
3. Save.

A new catalog does not appear in this portal until it is in that list. Employee Center (`/esc`) works differently: it finds items through topics.

## Step 5: create the catalog item

1. Open `sc_cat_item.list` and select **New**.
2. Fill in the form:
   - **Name:** Request Office Stationery
   - **Catalogs:** Nova Services
   - **Category:** Office Supplies
   - **Short description:** Order pens, notebooks and other supplies
   - **Price:** leave empty
3. Right-click the header and select **Save**, so you stay on the record and the related lists appear.

## Step 6: add the variables

1. In the **Variables** related list, select **New**.
2. Create the container start: **Type** Container Start, **Order** 100, **Question** Order details, **Name** order\_start. Choose the layout **2 Columns Wide, one side, then the other**, and tick **Display title**.
3. Create the remaining variables in the sheet’s order. Set **Type** first, because it changes the other fields.
4. For each Select Box, save it, then add its options in the **Question Choices** related list. Use a readable **Text** (Notebook) and the exact **Value** from the sheet (notebook).
5. For Quantity, open **Type Specifications** and set **Validation Regex** to Number.
6. Select **Try It** on the item to preview the form.

Scripts and flows use the **Name** and the choice **Value**, never the labels. Do not rename them after building on top of them.

**Check:** Requested for and Stationery item are on the left, Quantity and Office on the right, and Comments spans the full width below.

## Step 7: build the flow

1. Open **Process Automation > Workflow Studio**. Select **New > Flow** and name it `Nova - Stationery request`.
2. In the flow properties, set **Run As** to **System User**. The requester has no right to create tasks, so the flow must not run as them.
3. Under **Trigger**, choose **Service Catalog**.
4. Add the action **Create Catalog Task** and set:
   - **Requested Item:** drag the pill Trigger > Requested Item Record
   - **Short description:** Deliver stationery
   - **Fields:** add Assignment group = Nova Facilities
   - **Template Catalog Item:** Request Office Stationery
   - **Catalog Variables:** move all the variables to the right
   - **Wait:** ticked
5. Add the action **Update Record**. Set **Record** to Trigger > Requested Item Record, then set the field **State** to Closed Complete.
6. Select **Save**, then **Activate**.

**Wait** pauses the flow until the task closes. Without it, the RITM would close straight after the task is created.

## Step 8: attach the flow to the item

1. Return to the catalog item and open the **Process Engine** tab.
2. Clear **Workflow** if it has a value, and set **Flow** to Nova - Stationery request.
3. Select **Update**.

## Step 9: test

1. Impersonate Ben Carter and open `/sp`. Select **Catalog**, choose **Nova Services**, then **Office Supplies**.
2. Order 5 notebooks to Sydney and note the REQ number.
3. End impersonation. Open `sc_req_item.list` and find the RITM. See its variables, and its task in the **Catalog Tasks** related list.
4. Impersonate Farid Khan and open `sc_task.list`. Open the task, set **State** to Closed Complete, and update.
5. End impersonation and reload the RITM. Its state is now Closed Complete.
6. Run the other acceptance tests in the sheet.

To see what the flow did, open it in Workflow Studio and select **Executions**. Do this now while everything works, so you know what a healthy run looks like.

# Use case 2: software access request

By the end, the form reacts to what the user picks, contractors cannot see it, and a manager decides whether work starts. Take names and values from use case 2 in the [use case sheet](use-cases.md).

## Step 1: create the item and variables

1. Create the item **Request Software Access** in Nova Services > IT Services, as in use case 1.
2. Add the seven variables from the sheet. Leave Other details and End date non-mandatory, because UI policies will control them.

## Step 2: add the UI policies

Use a UI policy to show, hide, lock or require a field. Use a client script only when a UI policy cannot do the job.

1. On the item, open the **Catalog UI Policies** related list and select **New**.
2. Create the first policy:
   - **Short description:** Show Other details
   - **Catalog Conditions:** software\_type is Other
   - **Applies on a Catalog Item view:** ticked
   - **On load:** ticked
   - **Reverse if false:** ticked
3. Save. In **Catalog UI Policy Actions**, select **New**. Choose other\_details, set **Mandatory** to True and **Visible** to True, and tick **Clear the variable value** if it is shown.
4. Create a second policy, **Show End date**, with the condition access\_type is Temporary. Add the same kind of action for end\_date.

**Reverse if false** does the hiding. When the condition stops being true, the field becomes hidden and optional again.

## Step 3: add the client scripts

On the item, open **Catalog Client Scripts** and select **New** for each script. Set **UI Type** to **All** every time; the default can be Desktop, which does not run in the portal.

**Script 1.** Name: Show approval message. Type: onLoad.

```javascript
function onLoad() {
    g_form.addInfoMessage('Your manager approves this request before access is granted.');
}
```

**Script 2.** Name: Developer tools are temporary. Type: onChange. Variable: software\_type.

```javascript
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
```

**Script 3.** Name: Check end date. Type: onChange. Variable: end\_date.

```javascript
function onChange(control, oldValue, newValue, isLoading) {
    if (isLoading || newValue === '') {
        return;
    }
    g_form.hideFieldMsg('end_date', true);
    // Works for the default yyyy-MM-dd date format.
    var parts = newValue.split('-');
    var chosen = new Date(parts[0], parts[1] - 1, parts[2]);
    var today = new Date();
    today.setHours(0, 0, 0, 0);
    if (chosen <= today) {
        g_form.setValue('end_date', '');
        g_form.showFieldMsg('end_date', 'Pick a date after today.', 'error');
    }
}
```

**Script 4.** Name: Check business reason. Type: onSubmit.

```javascript
function onSubmit() {
    var reason = g_form.getValue('business_reason').trim();
    if (reason.length < 20) {
        g_form.addErrorMessage('Business reason must be at least 20 characters.');
        return false;
    }
    return true;
}
```

`return false` in an onSubmit script stops the submission.

## Step 4: add the user criteria

1. Open `user_criteria.list` and select **New**. Enter the name `Nova - Employees`, add Nova Employees to **Groups**, and submit.
2. Create `Nova - Contractors` with the group Nova Contractors.
3. Open the item. In the **Available For** related list, select **Edit** and add Nova - Employees.
4. In the **Not Available For** related list, select **Edit** and add Nova - Contractors.

ServiceNow checks Not Available For first, and a match there blocks the user whatever else they match. Criteria on a category do not automatically protect the items in it, so set them on the item too.

## Step 5: test the user criteria

1. Impersonate Ben Carter, open `/sp`, and look in IT Services. The item is there.
2. Impersonate Chen Li, then Dana Ortiz, then Maya Singh. None of them can find it, by browsing or by search.
3. If a result is wrong, end impersonation and open **Service Catalog > Catalog Administration > User Criteria Diagnostics**. Choose the user and the item, then select **Diagnose**.

Maya is the useful case: she is in neither group, and still cannot see the item. Once Available For has an entry, everyone else is shut out.

## Step 6: build the flow

Create the flow `Nova - Software access` with **Run As** set to System User and the Service Catalog trigger. Then add these steps:

1. **Get Catalog Variables.** Set **Submitted Request** to Trigger > Requested Item Record and **Template Catalog Item** to Request Software Access. Select software\_type and software\_name.
2. **Ask For Approval.**
   - **Record:** Trigger > Requested Item Record
   - **Approve when:** Anyone approves, with the pill Requested Item Record > Requested for > Manager
   - Add an **OR** rule set, **Reject when:** Anyone rejects, with the same pill
3. **If** Approval State (from step 2) is not Approved:
   1. **Update Record:** set the RITM’s State to Closed Incomplete.
   2. **End Flow.**
4. **If** software\_type (from step 1) is developer\_tool: add **Create Catalog Task** with Assignment group Nova Security, **Wait** ticked, and all variables selected.
5. **Else:** add **Create Catalog Task** with Assignment group Nova App Support, **Wait** ticked, and all variables selected.
6. **Update Record:** set the RITM’s State to Closed Complete.

Save, activate, and set this flow on the item’s **Process Engine** tab.

The reject rule matters. With only an approve rule, a rejection does not come back as Rejected. Step 3 deals with every “no” early, so the rest of the flow handles only approved requests.

## Step 7: test the approval

1. As Ben, order a Developer tool with an end date next month and a full business reason.
2. As Asha, open `/sp`, select **Approvals**, and approve it.
3. As admin, open the RITM. It has one task, assigned to Nova Security.
4. Order again with Business app and approve. The task goes to Nova App Support.
5. Order once more and reject it as Asha. There is no task, and the RITM is Closed Incomplete.
6. Run the remaining acceptance tests in the sheet.

# Use case 3: team equipment request

By the end, one script include serves both the form and the flow. Take names and values from use case 3 in the [use case sheet](use-cases.md).

## Step 1: create the server script include

This class holds the prices, the office groups and the calculations. Keeping them in one place means the form and the flow can never disagree.

1. Open `sys_script_include.list` and select **New**.
2. Enter the name `NovaCatalogUtils`. Leave **Glide AJAX enabled** unticked.
3. Replace the script with this one and submit:

```javascript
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
```

A multi-row variable set comes back as a JSON string with one object per row. `parseRows` turns it into an array you can loop over.

## Step 2: create the client-facing script include

Client scripts run in the browser and cannot call NovaCatalogUtils directly. This thin class receives their calls and passes them on.

1. Create another script include named `NovaCatalogAjax`.
2. Tick **Glide AJAX enabled**. If ServiceNow asks which roles may call it, choose `nova_requester`.
3. Use this script and submit:

```javascript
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
```

4. Open the record again and look at the **Access Controls** related list. It should hold one ACL with the operation **execute** and the role `nova_requester`.
5. If there is none, elevate your role to `security_admin` and create it: type **client\_callable\_script\_include**, operation **execute**, name `NovaCatalogAjax`, role `nova_requester`.

The ACL is the usual reason a GlideAjax call works for an admin and returns nothing for everyone else.

## Step 3: create the item and the variable sets

1. Create the item **Request Team Equipment** in IT Services. Add Nova - Employees to **Available For** and Nova - Contractors to **Not Available For**.
2. Add the item’s own variables from the sheet: orders 100 to 160, then 400 and 500.
3. In the **Variable Sets** related list, select **New**, then **Single-Row Variable Set**. Enter the title Nova Delivery Contact, the internal name `nova_delivery_contact` and order 200. Add its two variables.
4. Select **New** again, then **Multi-Row Variable Set**. Enter the title Equipment list, the internal name `equipment_list` and order 300.
5. In the set’s **Variable Set attributes** field, enter `max_rows=4`.
6. Add its four variables, and the choices for item.

Any other catalog item can now reuse the contact set through **Variable Sets > Edit**.

## Step 4: lock the calculated fields

1. On the item, create a UI policy **Lock calculated fields** with no condition. Add actions that set **Read only** to True for department, manager\_name and total\_cost.
2. Open the Equipment list variable set and create a UI policy there too. Set unit\_price and line\_total to read only.

Policies and scripts for the columns of a multi-row set belong on the set itself, not on the item.

## Step 5: call the server from the form

Create this script **on the item**. Name: Fill requester details. UI Type: All. Type: onChange. Variable: requested\_for.

```javascript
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
```

Three parts matter in every GlideAjax call:

- `sysparm_name` is the function to run in the script include.
- Every other parameter also starts with `sysparm_`, and the server reads it with `getParameter`.
- The answer arrives later, inside the callback. Code written after the call runs before the answer is back.

## Step 6: add the scripts for the rows

Create these two scripts **on the Equipment list variable set**, with UI Type All.

Name: Get unit price. Type: onChange. Variable: item.

```javascript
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
```

Name: Update line total. Type: onChange. Variable: quantity.

```javascript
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
```

## Step 7: check the list on submit

Create this script **on the item**. Name: Check equipment list. UI Type: All. Type: onSubmit.

```javascript
function onSubmit() {
    var value = g_form.getValue('equipment_list');
    var rows = value ? JSON.parse(value) : [];
    if (rows.length === 0) {
        g_form.addErrorMessage('Add at least one piece of equipment.');
        return false;
    }
    var seen = {};
    var total = 0;
    for (var i = 0; i < rows.length; i++) {
        if (seen[rows[i].item]) {
            g_form.addErrorMessage('Each item can appear once. Increase its quantity instead.');
            return false;
        }
        seen[rows[i].item] = true;
        total += parseInt(rows[i].line_total, 10) || 0;
    }
    g_form.setValue('total_cost', String(total));
    return true;
}
```

**Check:** as Ben, open the form in the portal and run tests 3-A to 3-C now. Fix the form before building the flow.

## Step 8: build the custom action

The flow needs the total, the Finance decision and the group name. A custom action gets all three from NovaCatalogUtils.

1. In Workflow Studio, select **New > Action** and name it `Nova - Evaluate equipment request`.
2. In **Inputs**, create one input: label Requested item ID, name `ritm_id`, type String, mandatory.
3. Select the **+** below Inputs and add a **Script** step.
4. In the step’s **Input Variables**, add `ritm_id` and drag in the action’s ritm\_id pill.
5. In the step’s **Output Variables**, add:
   - `total`, type Integer
   - `needs_finance`, type True/False
   - `group_name`, type String
   - `summary`, type String
6. Enter this script:

```javascript
(function execute(inputs, outputs) {
    var result = new global.NovaCatalogUtils().evaluateEquipment(inputs.ritm_id);
    outputs.total = result.total;
    outputs.needs_finance = result.needsFinance;
    outputs.group_name = result.groupName;
    outputs.summary = result.summary;
})(inputs, outputs);
```

7. Open the action’s own **Outputs** section. Create the same four outputs, save, and drag the matching Script step pill into each one.
8. Select **Test** and enter the sys\_id of a RITM from this item. Check the four values.
9. Select **Publish**. An unpublished action cannot be used in a flow.

The server works out the total again instead of trusting total\_cost, because a user can change browser values.

## Step 9: build the flow

Create `Nova - Team equipment` with **Run As** set to System User and the Service Catalog trigger. Then add:

1. **Nova - Evaluate equipment request.** Drag Trigger > Requested Item Record > Sys ID into ritm\_id.
2. **Ask For Approval** by the manager, with approve and reject rules as in use case 2.
3. **If** its Approval State is not Approved: **Update Record** to Closed Incomplete, then **End Flow**.
4. **If** needs\_finance (from step 1) is True:
   1. **Ask For Approval** with the group Nova Finance: Anyone approves, OR Anyone rejects.
   2. **If** that Approval State is not Approved: **Update Record** to Closed Incomplete, then **End Flow**.
5. **Look Up Record.** Table: Group. Condition: Name is the group\_name pill from step 1.
6. **Create Catalog Task.** Set Assignment group to the Group Record pill from step 5. Put the summary pill in Description. Select all the variables and tick **Wait**.
7. **Update Record:** set the RITM to Closed Complete.

Step 5 is what makes the assignment follow the variable. A new office needs only one new line in NovaCatalogUtils, and no flow change.

Save, activate, and set the flow on the item. Then run tests 3-D to 3-G.

# Use case 4: new starter onboarding

By the end, one form drives two approvals, three parallel tasks and three series tasks. The steps are shorter here, because most of the skills are from earlier sections. Take names and values from use case 4 in the [use case sheet](use-cases.md).

## Step 1: create the item and its criteria

1. Create the item **New Starter Onboarding** in Nova Services > People Services.
2. Create the user criteria `Nova - HR` with the group Nova HR, and add it to the item’s **Available For**.
3. Add the item variables from the sheet, including both containers.
4. Create the multi-row set **Application access** with the internal name `app_access` and order 300, then add its three variables.

## Step 2: add the UI policies

| Policy | Condition | Applies on | Action |
| --- | --- | --- | --- |
| Show Laptop type | needs\_laptop is Yes | Catalog item view | laptop\_type: mandatory and visible; Reverse if false ticked |
| Lock Department | None | Catalog item view | department: read only |
| Hide asset tag on order | None | Catalog item view only | asset\_tag: visible False |

For the asset tag policy, make sure **Applies on Catalog Tasks** and **Applies on Requested Items** are unticked. The field then stays visible to the IT team on the task.

## Step 3: add the client scripts

Create all three on the item, with UI Type All.

Name: Check start date. Type: onChange. Variable: start\_date.

```javascript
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
```

Name: Fill department. Type: onChange. Variable: line\_manager. Write this one yourself: copy Fill requester details from use case 3 and remove the two lines that set manager\_name. The script include needs no change.

Name: Check applications. Type: onSubmit.

```javascript
function onSubmit() {
    var value = g_form.getValue('app_access');
    var rows = value ? JSON.parse(value) : [];
    var seen = {};
    for (var i = 0; i < rows.length; i++) {
        if (seen[rows[i].application]) {
            g_form.addErrorMessage('Each application can appear only once.');
            return false;
        }
        seen[rows[i].application] = true;
    }
    return true;
}
```

## Step 4: extend the script include

Open `NovaCatalogUtils` and paste this function just above the line `type: 'NovaCatalogUtils'`. Keep the comma at the end.

```javascript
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
```

## Step 5: build the custom action

Create the action `Nova - Build onboarding plan` the same way as in use case 3, with the input `ritm_id`. Give both the Script step and the action these outputs:

| Output | Type |
| --- | --- |
| starter\_name | String |
| group\_name | String |
| app\_count | Integer |
| app\_summary | String |
| needs\_security | True/False |

```javascript
(function execute(inputs, outputs) {
    var plan = new global.NovaCatalogUtils().buildOnboardingPlan(inputs.ritm_id);
    outputs.starter_name = plan.starterName;
    outputs.group_name = plan.groupName;
    outputs.app_count = plan.appCount;
    outputs.app_summary = plan.appSummary;
    outputs.needs_security = plan.needsSecurity;
})(inputs, outputs);
```

Map the outputs, then select **Publish**.

## Step 6: build the first half of the flow

Create `Nova - Onboarding` with **Run As** set to System User and the Service Catalog trigger.

1. **Nova - Build onboarding plan**, with the RITM’s Sys ID.
2. **Get Catalog Variables:** select needs\_laptop, needs\_desk and line\_manager.
3. **Look Up Record** on Group, where Name is group\_name.
4. **Ask For Approval** by the line\_manager pill, with approve and reject rules.
5. **If** not Approved: **Update Record** to Closed Incomplete, then **End Flow**.
6. **If** needs\_security is True:
   1. **Ask For Approval** by the group Nova Security, with approve and reject rules.
   2. **If** not Approved: **Update Record** to Closed Incomplete, then **End Flow**.

## Step 7: add the parallel tasks

1. Add the flow logic **Do the following in parallel**.
2. Use its **+** icon to create three paths.
3. In each path, add an **If**. Inside the If, add **Create Catalog Task** with **Wait** ticked:

| Path | If | Short description | Assignment group |
| --- | --- | --- | --- |
| 1 | needs\_laptop is Yes | Prepare laptop for \[starter\_name\] | Group Record from the look-up |
| 2 | needs\_desk is Yes | Set up desk for \[starter\_name\] | Nova Facilities |
| 3 | app\_count is greater than 0 | Create accounts for \[starter\_name\] | Nova App Support |

4. Replace \[starter\_name\] with the pill from step 1 of the flow.
5. On the laptop task, include asset\_tag and laptop\_type in **Catalog Variables**.
6. On the accounts task, put the app\_summary pill in **Description**.

The three tasks open together. The flow moves past the block only when every path has finished. A path whose If is false finishes at once.

## Step 8: add the series tasks

Below the parallel block, not inside it, add these one under the other. Tick **Wait** on all of them.

| Order | Short description | Assignment group | Extra |
| --- | --- | --- | --- |
| 1 | Set up workstation for \[starter\_name\] | Group Record from the look-up | Include asset\_tag in Catalog Variables |
| 2 | Issue badge for \[starter\_name\] | Nova Security |  |
| 3 | Run day-one orientation for \[starter\_name\] | Nova HR |  |

Then add **Update Record** to set the RITM to Closed Complete. Save, activate, and set the flow on the item.

Series needs no special block: **Wait** alone makes each task hold back the next. If you clear Wait on these three, they all open at once.

## Step 9: test

Run tests 4-A to 4-G in order, and keep the RITM open in a second tab as admin. Reload it after each step and watch the **Catalog Tasks** list.

Test 4-D proves that tasks share data. IT typed the asset tag on one task, it was saved to the RITM’s variable, and the next task shows the same variable.

## Final check

You are ready when you can do these without the guide:

- [ ] Build a new catalog item with a container, a UI policy and a client script
- [ ] Explain why Dana cannot see an item that Ben can
- [ ] Trace one order from REQ to RITM to SCTASK
- [ ] Call a script include from a client script and from a flow
- [ ] Turn two series tasks into parallel tasks, and back again
- [ ] Find out why a flow stopped, using its execution details

# Fix common problems

Find the symptom, then check the causes in the order given.

## Portal and access

| Symptom | Check |
| --- | --- |
| The catalog is missing from the portal | Nova Services is in the Catalogs list of the `sp` portal record |
| The category is missing | It is active, belongs to Nova Services, and holds at least one item the user can see |
| The item is missing for everyone | The item is active, has a catalog and category, and is not hidden on Service Portal |
| The item is missing for one user | User Criteria Diagnostics for that user and item |
| A user can see an item they should not | Available For has an entry, and you are impersonating rather than testing as admin |
| A group change has no effect | End impersonation and impersonate the user again |

## Form behaviour

| Symptom | Check |
| --- | --- |
| A client script does not run in the portal | UI Type is All, the script is active, and the variable is the right one |
| GlideAjax works for admin but not for Ben | The execute ACL on NovaCatalogAjax has the role `nova_requester`, and Ben has that role |
| GlideAjax returns nothing for anyone | Glide AJAX enabled is ticked, and `sysparm_name` matches the function name exactly |
| The multi-row set does not appear | It comes after Container End, not inside a container |
| Row scripts do not run | They are on the variable set, not on the item |
| A valid date is refused | The user’s date format is not yyyy-MM-dd |

## Flow and tasks

| Symptom | Check |
| --- | --- |
| No task and no approval | The flow is active and set on the item, and the parent REQ is approved |
| The flow stops with an access error | Run As is System User |
| No approval is created | The user in Requested for has a manager |
| The task has no assignment group | The group name matches NovaCatalogUtils exactly |
| The custom action is not listed in the flow | The action is published |
| Series tasks all open at once | Wait is ticked on each one |
| The RITM closes too early | Wait is ticked on the last task |
| A changed flow behaves the old way | It was activated after the change; running requests keep the old version, so submit a new one |

For any flow problem, open the flow, select **Executions**, and open the latest run. The first step with an error shows the values it received.

## ServiceNow documentation

- [Create Catalog Task action](https://www.servicenow.com/docs/r/build-workflows/workflow-studio/create-catalog-task-flow-designer.html)
- [Get Catalog Variables action](https://www.servicenow.com/docs/r/build-workflows/workflow-studio/get-cat-variables-flow-designer.html)
- [Ask for Approval action](https://www.servicenow.com/docs/r/build-workflows/workflow-studio/ask-approval-flow-designer.html)
- [Do the following in parallel](https://www.servicenow.com/docs/r/zurich/build-workflows/workflow-studio/flow-logic-do-following-in-parallel.html)
- [Script step in custom actions](https://www.servicenow.com/docs/r/build-workflows/workflow-studio/javascript-step-action-designer.html)
- [Variable sets and multi-row limits](https://www.servicenow.com/docs/r/servicenow-platform/service-catalog/c_ServiceCatalogVariableSets.html)
- [Apply user criteria to items and categories](https://www.servicenow.com/docs/r/servicenow-platform/service-catalog/t_AppUserCritItemsCat.html)
- [Debug user criteria](https://www.servicenow.com/docs/r/zurich/servicenow-platform/service-catalog/debug-user-criteria-cat-item.html)
- [Script includes](https://www.servicenow.com/docs/r/api-reference/scripts/c_ScriptIncludes.html)
