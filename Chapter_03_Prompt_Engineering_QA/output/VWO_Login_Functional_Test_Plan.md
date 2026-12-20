# Functional Test Plan – VWO Login Module

> Status: **DRAFT for review.** Items marked **Requires clarification** are not defined in the approved requirements. No password rules, error messages, or session timeouts have been assumed. Anything labelled **(Recommendation)** is a proposal, not an approved requirement.

---

## 0. Document Control

| Field | Value |
|---|---|
| Test Plan ID | TP-VWO-LOGIN-001 |
| Title | Functional Test Plan – Login Module, https://app.vwo.com/ |
| Version | 0.1 (Draft) |
| Author | QA Engineer (to be filled) |
| Reviewer / Approver | To be filled |
| Date | 2026-11-28 |

### Approved Requirements (basis of this plan)

| Req ID (proposed) | Requirement |
|---|---|
| REQ-01 | Registered users can log in with valid credentials. |
| REQ-02 | Invalid credentials must not grant access. |
| REQ-03 | Email and password are mandatory. |
| REQ-04 | Successful login opens the authenticated dashboard. |

*Req IDs are proposed here for traceability only.*

---

## 1. Test Plan

### 1.1 Objective
- Verify that registered users can log in with valid credentials (REQ-01).
- Verify that invalid credentials never grant access (REQ-02).
- Verify that email and password are enforced as mandatory fields (REQ-03).
- Verify that a successful login lands the user on the authenticated dashboard (REQ-04).
- Surface unspecified behavior as open questions rather than assume it.

### 1.2 Scope

**In Scope**

| # | Item |
|---|---|
| 1 | Login page UI: email field, password field, login submit action |
| 2 | Login with valid registered credentials |
| 3 | Login with invalid credentials (wrong password, wrong email, unregistered user) |
| 4 | Empty-field validation (email empty, password empty, both empty) |
| 5 | Redirect to the authenticated dashboard after successful login |
| 6 | Basic access check: dashboard is reachable only after authentication |
| 7 | Boundary inputs supported by requirements (empty, whitespace-only, leading/trailing spaces) |

**Out of Scope** (not covered by the supplied requirements)

| # | Item | Note |
|---|---|---|
| 1 | Registration / sign-up | Separate module |
| 2 | Forgot / reset password | Not in requirements |
| 3 | SSO, 2FA/MFA, social login | Not in requirements; **Requires clarification** whether present |
| 4 | Account lockout / brute-force protection | **Requires clarification** |
| 5 | Session timeout and "remember me" | **Requires clarification** |
| 6 | Dashboard feature testing | Only landing is verified |
| 7 | Performance, load, penetration testing | Non-functional |
| 8 | Detailed accessibility, localization | Not in requirements |

### 1.3 Inclusions (test types)
Functional (positive, negative, boundary), UI validation of mandatory fields, navigation/redirect, basic cross-browser smoke.

### 1.4 Test Environments and Test Data

**Environment needs**

| Item | Requirement |
|---|---|
| Application URL | https://app.vwo.com/ (**Requires clarification:** production vs. staging/test account for testing) |
| Browsers | **(Recommendation)** Latest Chrome, Firefox, Edge; Safari if available |
| OS | **(Recommendation)** Windows 10/11; macOS for Safari |
| Network | Stable internet access |
| Tools | Browser DevTools, test management/defect tool (TBD) |

**Test data**

| ID | Data Set | Purpose | Source |
|---|---|---|---|
| TD-01 | Valid registered email + correct password | Positive login | Dedicated test account (to be provided) |
| TD-02 | Valid registered email + incorrect password | Negative | Derived from TD-01 |
| TD-03 | Unregistered email + any password | Negative | Any non-registered address |
| TD-04 | Malformed email (e.g., missing "@") | Negative | Created by tester; expected handling **Requires clarification** |
| TD-05 | Empty email / empty password / both empty | Mandatory-field checks | N/A |
| TD-06 | Whitespace-only values | Boundary | Created by tester |
| TD-07 | Valid credentials with leading/trailing spaces | Boundary | Derived from TD-01 |
| TD-08 | Valid email in different letter case | Boundary; expected handling **Requires clarification** | Derived from TD-01 |

> Use only test accounts. Do not use real customer credentials. Credentials should not be stored in this document.

### 1.5 Defect Reporting Procedure
**(Recommendation)**
1. Log each defect in the agreed defect tracker with: title, steps, expected vs. actual, environment/browser, screenshot or video, linked test case and requirement.
2. Severity: Critical (login broken or invalid credentials grant access), High, Medium, Low.
3. Defects that let invalid credentials in are always Critical.
4. Retest and regression-check after each fix.

---

## 2. Test Strategy

| Aspect | Approach |
|---|---|
| Level | System-level functional testing through the UI |
| Technique | Requirement-based testing, equivalence partitioning, boundary value analysis, error guessing |
| Execution | Manual first; **(Recommendation)** automate stable positive/negative cases for regression afterward |
| Prioritization | P1: valid login, invalid credentials, mandatory fields, dashboard access. P2: boundary cases |
| Traceability | Every scenario maps to a requirement (matrix in Section 2.2) |
| Oracle for unspecified behavior | Where expected result is not defined, record observed behavior, mark **Requires clarification**, and do not pass/fail it until confirmed |

### 2.1 Test Scenarios

Type: P = Positive, N = Negative, B = Boundary. Expected results are limited to what the requirements state.

| ID | Scenario | Type | Pri | Req | Test Data | Expected Result |
|---|---|---|---|---|---|---|
| LG-01 | Login with valid registered email and password | P | P1 | REQ-01 | TD-01 | User is logged in |
| LG-02 | Dashboard opens after successful login | P | P1 | REQ-04 | TD-01 | Authenticated dashboard is displayed |
| LG-03 | Login with valid email, incorrect password | N | P1 | REQ-02 | TD-02 | Access not granted; user stays unauthenticated. Error message text: **Requires clarification** |
| LG-04 | Login with unregistered email | N | P1 | REQ-02 | TD-03 | Access not granted. Error message text: **Requires clarification** |
| LG-05 | Login with incorrect email and incorrect password | N | P1 | REQ-02 | Invalid pair | Access not granted |
| LG-06 | Login with malformed email format | N | P2 | REQ-02 | TD-04 | Access not granted. Client-side format validation behavior: **Requires clarification** |
| LG-07 | Submit with email empty, password filled | N | P1 | REQ-03 | TD-05 | Login not allowed; access not granted. Message text: **Requires clarification** |
| LG-08 | Submit with password empty, email filled | N | P1 | REQ-03 | TD-05 | Login not allowed; access not granted |
| LG-09 | Submit with both fields empty | N | P1 | REQ-03 | TD-05 | Login not allowed; access not granted |
| LG-10 | Submit with whitespace-only email and/or password | B | P2 | REQ-03 | TD-06 | Access not granted. Whether treated as empty: **Requires clarification** |
| LG-11 | Valid credentials with leading/trailing spaces | B | P2 | REQ-01 | TD-07 | **Requires clarification** (trim vs. reject). Record behavior |
| LG-12 | Valid email in different letter case | B | P2 | REQ-01 | TD-08 | **Requires clarification** (case sensitivity). Record behavior |
| LG-13 | Password and email field boundaries (very long input, special characters) | B | P3 | REQ-02 | Tester-created | Access not granted for invalid values; no crash or unhandled error. Length limits: **Requires clarification** |
| LG-14 | Direct access to dashboard URL without logging in | N | P1 | REQ-04 | None | Authenticated dashboard is not shown to an unauthenticated user. Redirect target: **Requires clarification** |
| LG-15 | After failed login, retry with valid credentials | P | P2 | REQ-01 | TD-02 then TD-01 | Login succeeds |
| LG-16 | Submit login using keyboard (Enter key) | P | P3 | REQ-01 | TD-01 | Behaves same as clicking the login button. **Requires clarification** if not specified |
| LG-17 | Browser Back after successful login / logout | N | P3 | REQ-04 | TD-01 | Observe behavior; expected result **Requires clarification** |
| LG-18 | Password field masks input | P | P3 | None (not stated) | TD-01 | **Requires clarification**; recommended to be masked |

### 2.2 Requirement Traceability

| Requirement | Scenarios |
|---|---|
| REQ-01 | LG-01, LG-11, LG-12, LG-15, LG-16 |
| REQ-02 | LG-03, LG-04, LG-05, LG-06, LG-13 |
| REQ-03 | LG-07, LG-08, LG-09, LG-10 |
| REQ-04 | LG-02, LG-14, LG-17 |

---

## 3. Test Schedule
**(Recommendation)** Dates to be set by the team.

| Phase | Activity | Duration (estimate) | Owner |
|---|---|---|---|
| 1 | Review requirements, resolve open questions | TBD | QA / BA |
| 2 | Prepare test data and environment | TBD | QA |
| 3 | Execute P1 scenarios | TBD | QA |
| 4 | Execute P2/P3 scenarios, retest defects | TBD | QA |
| 5 | Report and closure | TBD | QA Lead |

---

## 4. Test Deliverables

| Deliverable | Description |
|---|---|
| Test Plan | This document |
| Test cases | Detailed steps derived from Section 2.1 |
| Test data sheet | Data sets TD-01 to TD-08 |
| Requirements traceability matrix | Section 2.2, updated |
| Execution report | Pass/fail/blocked per scenario |
| Defect reports | With evidence |
| Open questions log | Clarifications and resolutions |
| Test summary report | Final outcome and sign-off recommendation |

---

## 5. Entry and Exit Criteria
*All criteria below are **recommendations**.*

### 5.1 Entry Criteria
- Requirements approved and baselined (REQ-01 to REQ-04).
- Test environment reachable and login page loads.
- At least one valid test account available and working.
- Test cases reviewed.
- Test plan reviewed by stakeholders.

### 5.2 Exit Criteria
- 100% of P1 scenarios executed; all P1 pass.
- At least 90% of P2/P3 scenarios executed (threshold to be agreed).
- No open Critical or High defects.
- All Medium/Low defects triaged and accepted or deferred.
- All **Requires clarification** items answered, or formally accepted as known gaps.
- Traceability matrix shows every requirement covered.

---

## 6. Test Execution

### 6.1 Entry Criteria
- Build/environment confirmed stable.
- Test data loaded and verified.
- Defect tracker access ready.

### 6.2 Exit Criteria
- Planned scenarios executed, results recorded with evidence.
- Blocked scenarios documented with reason.

---

## 7. Test Closure

### 7.1 Entry Criteria
- Execution exit criteria met.
- All defects have a status.

### 7.2 Exit Criteria
- Test summary report issued and reviewed.
- Open questions and residual risks documented.
- Artifacts archived.

---

## 8. Tools

| Purpose | Tool |
|---|---|
| Browsers | Chrome, Firefox, Edge (Safari if available) |
| Debugging | Browser DevTools |
| Test case management | TBD (e.g., Zephyr or spreadsheet) |
| Defect tracking | TBD (e.g., Jira) |
| Automation (optional) | **(Recommendation)** Playwright or Selenium for regression |
| Evidence | Screenshots / screen recording |

---

## 9. Risks, Mitigations, and Open Questions

### 9.1 Risks

| # | Risk | Impact | Mitigation (Recommendation) |
|---|---|---|---|
| R1 | Requirements omit error messages, password rules, lockout, session behavior | Unclear expected results | Resolve via open questions; record observed behavior meanwhile |
| R2 | Testing against a live/production system | Account lockout, data or security side effects | Use dedicated test accounts; confirm environment with owner |
| R3 | No test account or credentials available | Positive scenarios blocked | Request account before start |
| R4 | Possible CAPTCHA, bot protection, or MFA interfering | Execution blocked or flaky automation | Confirm with team; request test bypass if appropriate |
| R5 | Third-party or rate-limiting behavior triggered by repeated failed logins | Test account temporarily blocked | Limit failed attempts; keep spare accounts |
| R6 | UI changes without notice | Test case rework | Re-verify before each cycle |
| R7 | Browser differences | Inconsistent behavior | Smoke test across target browsers |

### 9.2 Open Questions (Requires clarification)

| # | Question | Affects |
|---|---|---|
| Q1 | Which environment should be tested (production or a test/staging instance), and is a dedicated test account available? | Entry, all |
| Q2 | What are the password rules (length, complexity)? | LG-13 |
| Q3 | What are the exact error messages for invalid credentials and empty fields? | LG-03 to LG-10 |
| Q4 | Is email validated for format on the client side? | LG-06 |
| Q5 | Is the email case-sensitive? Are leading/trailing spaces trimmed? | LG-10 to LG-12 |
| Q6 | What is the session timeout, and is there a "remember me" option? | Out of scope until defined |
| Q7 | Is there account lockout or rate limiting after repeated failures? | Out of scope until defined |
| Q8 | Are SSO, 2FA/MFA, or CAPTCHA part of the login flow? | Scope |
| Q9 | Where is an unauthenticated user redirected when opening the dashboard URL directly? | LG-14 |
| Q10 | What is expected on browser Back after login or logout? | LG-17 |
| Q11 | Should the password field be masked, and is a show/hide toggle expected? | LG-18 |
| Q12 | What does the dashboard display first for a new vs. returning user? | LG-02 |
| Q13 | Are there supported-browser and device requirements? | Environment |

---

## 10. Approvals

| Role | Name | Signature | Date |
|---|---|---|---|
| QA Engineer | | | |
| QA Lead | | | |
| Business Analyst / Product Owner | | | |
| Development Lead | | | |
