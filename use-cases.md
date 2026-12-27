# ServiceNow Request Management use cases

Four use cases take a learner from a first catalog item to a multi-team onboarding request. Build them in order, because each one reuses the users, groups, catalog and scripts from the one before.

## The four use cases

| Use case | Level | Catalog item | New skills |
| --- | --- | --- | --- |
| 1 | Easy | Request Office Stationery | Users, groups, catalog, category, item, variables, containers, one task |
| 2 | Medium | Request Software Access | UI policies, client scripts, user criteria, manager approval, tasks routed by a variable |
| 3 | Hard | Request Team Equipment | Variable sets, multi-row variable set, script includes, GlideAjax, custom action, two approvals |
| 4 | Expert | New Starter Onboarding | Everything above, plus parallel tasks, series tasks and data passed between tasks |

Try each use case from this sheet first. Open the matching section of the [step-by-step guide](step-by-step-guide.md) when stuck, or to compare afterwards. A use case is finished when every acceptance test in its last table passes.

All names start with “Nova”, a made-up company, so training records are easy to find and delete. Do the work in a personal developer instance, never in a company instance.

## Use case 1: office stationery (easy)

Any employee can order stationery from the portal, and the Facilities team delivers it. This use case also creates the users, groups, catalog and categories that the other three depend on.

### Requirements

| ID | Requirement | Configure |
| --- | --- | --- |
| 1.1 | Create the test role, groups and users listed below | sys\_user\_role, sys\_user\_group, sys\_user |
| 1.2 | Create a catalog called Nova Services | sc\_catalog |
| 1.3 | Create three categories in it: Office Supplies, IT Services, People Services | sc\_category |
| 1.4 | Show the catalog in Service Portal | Catalogs related list on the portal record |
| 1.5 | Create the item Request Office Stationery in Office Supplies | sc\_cat\_item |
| 1.6 | Lay out the form in two columns, with comments across the full width | Container Start, Split, End |
| 1.7 | Create one task for Nova Facilities and close the requested item when it is done | Flow, sc\_req\_item, sc\_task |

### Groups and role

Create the role `nova_requester` and add it to Nova Employees.

| Group | Role to add | Purpose |
| --- | --- | --- |
| Nova Employees | nova\_requester | Can order from the catalog |
| Nova Contractors | None | Blocked in use case 2 |
| Nova Managers | approver\_user | Approve requests |
| Nova Finance | approver\_user | Approves high-cost requests |
| Nova HR | itil, approver\_user | Orders onboarding, works HR tasks |
| Nova Security | itil, approver\_user | Works security tasks, approves admin access |
| Nova Facilities | itil | Works facilities tasks |
| Nova App Support | itil | Works application tasks |
| Nova IT Sydney | itil | Works Sydney IT tasks |
| Nova IT Bengaluru | itil | Works Bengaluru IT tasks |

### Users

| Name | User ID | Manager | Groups |
| --- | --- | --- | --- |
| Asha Rao | nova.asha | None | Nova Employees, Nova Managers |
| Ben Carter | nova.ben | Asha Rao | Nova Employees |
| Chen Li | nova.chen | Asha Rao | Nova Contractors |
| Dana Ortiz | nova.dana | Asha Rao | Nova Employees, Nova Contractors |
| Maya Singh | nova.maya | Asha Rao | None |
| Farid Khan | nova.farid | Asha Rao | Nova Employees, Nova Facilities |
| Grace Lee | nova.grace | Asha Rao | Nova Employees, Nova App Support |
| Sam Reed | nova.sam | Asha Rao | Nova Employees, Nova Security |
| Tom Walsh | nova.tom | Asha Rao | Nova Employees, Nova IT Sydney |
| Priya Nair | nova.priya | Asha Rao | Nova Employees, Nova IT Bengaluru |
| Ivan Petrov | nova.ivan | Asha Rao | Nova Employees, Nova Finance |
| Hana Sato | nova.hana | Asha Rao | Nova Employees, Nova HR |

Give every user a department, for example IT, Finance or HR. Use case 3 displays it.

### Variables

| Order | Type | Question | Name | Mandatory | Details |
| --- | --- | --- | --- | --- | --- |
| 100 | Container Start | Order details | order\_start | No | Layout: 2 columns wide |
| 110 | Requested For | Requested for | requested\_for | Yes |  |
| 120 | Select Box | Stationery item | stationery\_item | Yes | notebook, pens, stapler, whiteboard\_kit |
| 130 | Container Split |  | order\_split | No |  |
| 140 | Single Line Text | Quantity | quantity | Yes | Validation: Number |
| 150 | Select Box | Deliver to office | delivery\_office | Yes | sydney, bengaluru |
| 160 | Container End |  | order\_end | No |  |
| 200 | Multi Line Text | Comments | comments\_text | No |  |

### Acceptance tests

| Test | Run as | Do | Expect |
| --- | --- | --- | --- |
| 1-A | Ben Carter | Open `/sp`, choose Nova Services, then Office Supplies | The item is listed and the form shows two columns |
| 1-B | Ben Carter | Submit 5 notebooks to Sydney | One REQ and one RITM are created |
| 1-C | Farid Khan | Open the catalog task | It is assigned to Nova Facilities and shows the variables |
| 1-D | Farid Khan | Close the task as Closed Complete | The RITM becomes Closed Complete |
| 1-E | Ben Carter | Type “five” as the quantity | The form refuses to submit |

## Use case 2: software access (medium)

Employees request access to software, their manager approves, and the right team grants it. Contractors must not see the item at all.

### Requirements

| ID | Requirement | Configure |
| --- | --- | --- |
| 2.1 | Create the item Request Software Access in IT Services | sc\_cat\_item |
| 2.2 | When Software type is Other, show Other details and make it mandatory | Catalog UI policy |
| 2.3 | When Access type is Temporary, show End date and make it mandatory | Catalog UI policy |
| 2.4 | Show a message about approval when the form opens | onLoad client script |
| 2.5 | When Software type is Developer tool, set Access type to Temporary | onChange client script |
| 2.6 | Reject an End date that is today or earlier | onChange client script |
| 2.7 | Reject a Business reason shorter than 20 characters | onSubmit client script |
| 2.8 | Available For Nova Employees, Not Available For Nova Contractors | User criteria |
| 2.9 | The requester’s manager approves; a rejection closes the RITM with no task | Ask For Approval, If, End Flow |
| 2.10 | Developer tool goes to Nova Security, everything else to Nova App Support | If and Else flow logic |

### Variables

| Order | Type | Question | Name | Mandatory | Details |
| --- | --- | --- | --- | --- | --- |
| 100 | Requested For | Requested for | requested\_for | Yes |  |
| 200 | Select Box | Software type | software\_type | Yes | business\_app, developer\_tool, other |
| 300 | Single Line Text | Software name | software\_name | Yes |  |
| 400 | Multi Line Text | Other details | other\_details | By UI policy | Hidden by default |
| 500 | Multiple Choice | Access type | access\_type | Yes | permanent, temporary |
| 600 | Date | End date | end\_date | By UI policy | Hidden by default |
| 700 | Multi Line Text | Business reason | business\_reason | Yes | At least 20 characters |

### User criteria results

Not Available For always wins, so Dana is blocked even though she is an employee.

| Impersonate | In Nova Employees | In Nova Contractors | Sees the item |
| --- | --- | --- | --- |
| Ben Carter | Yes | No | Yes |
| Chen Li | No | Yes | No |
| Dana Ortiz | Yes | Yes | No |
| Maya Singh | No | No | No |

### Acceptance tests

| Test | Run as | Do | Expect |
| --- | --- | --- | --- |
| 2-A | Ben, Chen, Dana, Maya | Open IT Services and search for the item | Only Ben finds it |
| 2-B | Ben Carter | Choose Other, then change to Business app | Other details appears, then disappears |
| 2-C | Ben Carter | Choose Developer tool | Access type becomes Temporary and End date appears |
| 2-D | Ben Carter | Enter yesterday as End date | The date is cleared and an error shows |
| 2-E | Ben Carter | Submit with the reason “need it” | The form refuses to submit |
| 2-F | Asha Rao | Approve a Developer tool request | One task for Nova Security |
| 2-G | Asha Rao | Approve a Business app request | One task for Nova App Support |
| 2-H | Asha Rao | Reject a request | No task, and the RITM is Closed Incomplete |

## Use case 3: team equipment (hard)

An employee orders several pieces of equipment in one request. The form fills in user details and prices from the server, Finance approves large orders, and the task goes to the IT team for the chosen office.

### Requirements

| ID | Requirement | Configure |
| --- | --- | --- |
| 3.1 | Create the item Request Team Equipment in IT Services, available to Nova Employees | sc\_cat\_item, user criteria |
| 3.2 | Create a reusable single-row set for contact details | Variable set |
| 3.3 | Create a multi-row set for the equipment list, at most 4 rows | Multi-row variable set, `max_rows=4` |
| 3.4 | Keep prices, office groups and calculations in one server class | Script include NovaCatalogUtils |
| 3.5 | Let client scripts call that class | Script include NovaCatalogAjax, Glide AJAX enabled |
| 3.6 | Fill in Department and Manager when Requested for changes | onChange client script, GlideAjax |
| 3.7 | Fill in Unit price and Line total inside each row | onChange client scripts on the multi-row set |
| 3.8 | Block an empty list or a repeated item, then set the total | onSubmit client script |
| 3.9 | Recalculate the total on the server and find the IT group name | Custom action with a Script step |
| 3.10 | The manager approves; Nova Finance also approves when the total is above 3,000 | Two Ask For Approval actions |
| 3.11 | Assign the task to the IT group that matches Deliver to office | Look Up Record, Create Catalog Task |

### Item variables

The containers must end before the multi-row set, because a multi-row set does not display inside a container.

| Order | Type | Question | Name | Mandatory | Details |
| --- | --- | --- | --- | --- | --- |
| 100 | Container Start | Requester details | requester\_start | No | Layout: 2 columns wide |
| 110 | Requested For | Requested for | requested\_for | Yes |  |
| 120 | Single Line Text | Department | department | No | Read-only by UI policy |
| 130 | Container Split |  | requester\_split | No |  |
| 140 | Single Line Text | Manager | manager\_name | No | Read-only by UI policy |
| 150 | Select Box | Deliver to office | delivery\_office | Yes | sydney, bengaluru |
| 160 | Container End |  | requester\_end | No |  |
| 200 | Variable set | Nova Delivery Contact | nova\_delivery\_contact |  | Single row |
| 300 | Variable set | Equipment list | equipment\_list |  | Multi row |
| 400 | Multi Line Text | Business reason | business\_reason | Yes |  |
| 500 | Single Line Text | Estimated total | total\_cost | No | Read-only by UI policy |

### Variables inside the sets

| Set | Order | Type | Question | Name | Mandatory | Details |
| --- | --- | --- | --- | --- | --- | --- |
| Nova Delivery Contact | 100 | Single Line Text | Contact phone | contact\_phone | Yes |  |
| Nova Delivery Contact | 200 | Multi Line Text | Delivery notes | delivery\_notes | No |  |
| Equipment list | 100 | Select Box | Item | item | Yes | laptop, monitor, dock, headset |
| Equipment list | 200 | Single Line Text | Quantity | quantity | Yes | Whole number, 1 to 10 |
| Equipment list | 300 | Single Line Text | Unit price | unit\_price | No | Read-only by UI policy |
| Equipment list | 400 | Single Line Text | Line total | line\_total | No | Read-only by UI policy |

### Price list

Prices are made up and live in the script include, not on the form.

| Item | Value | Unit price |
| --- | --- | --- |
| Laptop | laptop | 1,500 |
| Monitor | monitor | 350 |
| Docking station | dock | 200 |
| Headset | headset | 90 |

### Acceptance tests

| Test | Run as | Do | Expect |
| --- | --- | --- | --- |
| 3-A | Ben Carter | Open the form | Department and Manager (Asha Rao) are filled in |
| 3-B | Ben Carter | Add a row: monitor, quantity 2 | Unit price 350, Line total 700 |
| 3-C | Ben Carter | Submit with no rows, then with two laptop rows | Both are refused with a message |
| 3-D | Ben, Asha, Priya | Order 1 laptop and 1 headset to Bengaluru | Total 1,590, no Finance approval, task goes to Nova IT Bengaluru |
| 3-E | Ben, Asha, Ivan, Tom | Order 2 laptops and 1 monitor to Sydney | Total 3,350, Finance approves, task goes to Nova IT Sydney |
| 3-F | Ben, Asha, Ivan | Repeat 3-E, but Ivan rejects | No task, and the RITM is Closed Incomplete |
| 3-G | Chen Li | Search for the item | Not found |

## Use case 4: new starter onboarding (expert)

HR submits one form for a new starter, and up to six tasks across five teams follow from it. It repeats the earlier skills with less help and adds parallel and series tasks.

### Flow

```mermaid
flowchart TD
    A[HR submits form] --> B[Build the plan<br/>custom action]
    B --> C{Line manager approves?}
    C -- rejected --> X[RITM Closed Incomplete, flow ends]
    C -- approved --> S{Any admin access?}
    S -- yes --> D{Nova Security approves?}
    D -- rejected --> X
    S -- no --> P[Start parallel tasks]
    D -- approved --> P
    P --> L[Prepare the laptop<br/>IT group for the office]
    P --> K[Set up the desk<br/>Nova Facilities]
    P --> N[Create app accounts<br/>Nova App Support]
    L --> W[Set up workstation<br/>IT group for the office]
    K --> W
    N --> W
    W --> G[Issue the badge<br/>Nova Security]
    G --> O[Day-one orientation<br/>Nova HR]
    O --> Z[RITM Closed Complete]
```

RITM Closed Incomplete, flow ends\
rejected\
rejected\
HR submits form · one starter per RITM\
Build the plan · custom action\
Manager approves · chosen line manager\
Security approves · only if admin access\
In parallel: all start together, the flow waits for all three\
Prepare the laptop · IT group for the office\
Set up the desk · Nova Facilities\
Create app accounts · Nova App Support\
In series: each starts when the one before it closes\
Set up workstation · IT group for the office\
Issue the badge · Nova Security\
Day-one orientation · Nova HR\
RITM Closed Complete

### Requirements

| ID | Requirement | Configure |
| --- | --- | --- |
| 4.1 | Create the item New Starter Onboarding in People Services, available to Nova HR only | sc\_cat\_item, user criteria |
| 4.2 | Two containers: Starter details and Workplace | Container Start, Split, End |
| 4.3 | List the applications needed, one per row | Multi-row variable set |
| 4.4 | Show Laptop type only when a laptop is needed | Catalog UI policy |
| 4.5 | Reject a past Start date and warn when it is under 5 days away | onChange client script |
| 4.6 | Fill in Department from the chosen line manager | GlideAjax, reusing NovaCatalogAjax |
| 4.7 | Block repeated applications | onSubmit client script |
| 4.8 | Work out the IT group, the app list and whether Security must approve | New function in NovaCatalogUtils, custom action |
| 4.9 | The line manager approves; Nova Security also approves any admin access | Two Ask For Approval actions |
| 4.10 | Run the laptop, desk and account tasks in parallel, skipping any not needed | Do the following in parallel, If |
| 4.11 | Then run the workstation, badge and orientation tasks in series | Create Catalog Task with Wait |
| 4.12 | IT enters an asset tag on the laptop task, and the workstation task shows it | Variable shared between tasks |

### Item variables

| Order | Type | Question | Name | Mandatory | Details |
| --- | --- | --- | --- | --- | --- |
| 100 | Container Start | Starter details | starter\_start | No | Layout: 2 columns wide |
| 110 | Single Line Text | First name | first\_name | Yes |  |
| 120 | Single Line Text | Last name | last\_name | Yes |  |
| 130 | Date | Start date | start\_date | Yes |  |
| 140 | Container Split |  | starter\_split | No |  |
| 150 | Reference | Line manager | line\_manager | Yes | Table sys\_user, qualifier `active=true` |
| 160 | Single Line Text | Department | department | No | Read-only by UI policy |
| 170 | Select Box | Office | office | Yes | sydney, bengaluru |
| 180 | Container End |  | starter\_end | No |  |
| 200 | Container Start | Workplace | workplace\_start | No | Layout: 2 columns wide |
| 210 | Yes / No | Needs a laptop? | needs\_laptop | Yes |  |
| 220 | Select Box | Laptop type | laptop\_type | By UI policy | standard, developer |
| 230 | Container Split |  | workplace\_split | No |  |
| 240 | Yes / No | Needs a desk? | needs\_desk | Yes |  |
| 250 | Container End |  | workplace\_end | No |  |
| 300 | Variable set | Application access | app\_access |  | Multi row |
| 400 | Single Line Text | Laptop asset tag | asset\_tag | No | Hidden on the order form, shown on tasks |

### Variables inside Application access

| Order | Type | Question | Name | Mandatory | Details |
| --- | --- | --- | --- | --- | --- |
| 100 | Select Box | Application | application | Yes | crm, payroll, reporting, email |
| 200 | Select Box | Access level | access\_level | Yes | standard, admin |
| 300 | Single Line Text | Reason | reason | No |  |

### Acceptance tests

Use Asha Rao as the line manager in every test.

| Test | Run as | Do | Expect |
| --- | --- | --- | --- |
| 4-A | Hana Sato, then Ben Carter | Search for the item | Only Hana finds it |
| 4-B | Hana, Asha | Order for Sydney with a laptop, a desk and email (standard); approve | No Security approval, and three tasks open at once |
| 4-C | Tom Walsh | On 4-B, enter asset tag LT-1001 and close only the laptop task | The workstation task does not exist yet |
| 4-D | Farid, Grace, then Tom | Close the other two parallel tasks | The workstation task appears and shows LT-1001 |
| 4-E | Tom, Sam, Hana | Close the three series tasks | Each appears only after the last closes, then the RITM is Closed Complete |
| 4-F | Hana, Asha, Sam | Order with no laptop and crm (admin); approve | Sam is asked to approve, and no laptop task is created |
| 4-G | Hana, Asha, Sam | Repeat 4-F, but Sam rejects | No tasks, and the RITM is Closed Incomplete |

## Coverage

Every topic is taught once, and most are practised again in a later use case.

| Topic | Learned in | Practised again in |
| --- | --- | --- |
| Users, groups and roles | 1 |  |
| Catalog, categories, portal visibility | 1 |  |
| Catalog item form (sc\_cat\_item) | 1 | 2, 3, 4 |
| Variables | 1 | 2, 3, 4 |
| Containers | 1 | 3, 4 |
| Flow with a Service Catalog trigger | 1 | 2, 3, 4 |
| Requested item and catalog task | 1 | 2, 3, 4 |
| UI policies | 2 | 3, 4 |
| Client scripts: onLoad | 2 |  |
| Client scripts: onChange, onSubmit | 2 | 3, 4 |
| User criteria: Available For | 2 | 3, 4 |
| User criteria: Not Available For | 2 |  |
| Impersonation tests | 1 | 2, 3, 4 |
| Manager approval and rejection | 2 | 3, 4 |
| Group approval | 3 | 4 |
| Task assignment based on a variable | 2 | 3, 4 |
| Single-row variable set | 3 |  |
| Multi-row variable set | 3 | 4 |
| Script include | 3 | 4 |
| Script include called from a client script | 3 | 4 |
| Script include called from a custom flow action | 3 | 4 |
| Several tasks on one requested item | 4 |  |
| Parallel tasks | 4 |  |
| Series tasks | 4 |  |
