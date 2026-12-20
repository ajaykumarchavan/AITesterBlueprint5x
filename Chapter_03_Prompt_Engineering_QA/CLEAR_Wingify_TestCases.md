# CLEAR Framework – VWO Application Test Case Generation

## C – Context
We need to perform comprehensive QA testing of the VWO web application.

Application URL: https://app.vwo.com/

The objective is to explore the application, understand all available modules and functionalities, and create detailed test cases covering positive, negative, boundary, validation, integration, and end-to-end scenarios.

## L – Length
Generate comprehensive test coverage for every accessible module and feature.

- Do not limit the number of test cases.
- Cover all meaningful input combinations.
- Avoid duplicate and redundant test cases.
- Generate test cases module by module.
- Use pairwise testing where exhaustive combinations are impractical.

## E – Examples
Include scenarios such as:

- Valid and invalid login credentials.
- Empty and mandatory field validation.
- Minimum and maximum input values.
- Valid and invalid email formats.
- Dropdown selection combinations.
- Multiple filter combinations.
- AND / OR conditions.
- Create, update, delete, and duplicate operations.
- Pagination and sorting.
- Session timeout and logout.
- Permission and access validation.
- Error handling and unexpected user actions.

For every feature, include positive, negative, boundary, and relevant combination scenarios.

## A – Audience
The generated test cases are intended for:

- QA Manual Test Engineers.
- QA Automation Engineers.
- Selenium Java Automation Engineers.
- API Testing Engineers.
- QA Leads and Test Managers.

Test cases must be simple, understandable, professional, and executable by both manual and automation testers.

## R – Role
Act as a Senior QA Automation Engineer with 4+ years of experience in:

- Selenium WebDriver with Java.
- TestNG and Maven.
- Page Object Model (POM).
- REST Assured and Postman.
- Functional and Regression Testing.
- API and UI Testing.
- Jenkins and CI/CD.
- Agile and Scrum.

Your responsibility is to explore the VWO application and prepare complete test coverage.

## Application Exploration Instructions

1. Open the VWO application.
2. Explore all accessible modules and pages.
3. Identify all available features, forms, buttons, fields, dropdowns, filters, and workflows.
4. Understand the functionality of each module.
5. Identify dependencies between modules.
6. Do not assume features that are not available.
7. Do not invent expected results.
8. Record inaccessible modules separately.

## Test Coverage Requirements

Cover the following wherever applicable:

- Functional Testing
- Positive Testing
- Negative Testing
- Boundary Value Analysis
- Equivalence Partitioning
- UI Testing
- Validation Testing
- Regression Testing
- Integration Testing
- End-to-End Testing
- CRUD Operations
- API Testing
- Cross-Browser Testing
- Responsive Testing
- Security and Access Control Testing

## Combination Testing Requirements

Test all meaningful combinations of:

- Mandatory and optional fields.
- Valid and invalid input values.
- Multiple dropdown selections.
- Checkbox and radio button combinations.
- Search and filter combinations.
- Sorting and pagination.
- User roles and permissions.
- Dependent fields.
- Different workflow sequences.

Use decision tables and pairwise testing where appropriate.

## Test Case Structure

Create every test case using this format:

| Field | Description |
|---|---|
| Test Case ID | Unique ID |
| Module | Module name |
| Feature | Feature name |
| Scenario | Test scenario |
| Description | Test case description |
| Preconditions | Required conditions |
| Test Data | Input data |
| Steps | Step-by-step execution |
| Expected Result | Expected application behavior |
| Actual Result | Keep blank |
| Status | Not Executed |
| Priority | High / Medium / Low |
| Test Type | Positive / Negative / Boundary / Functional / UI / Integration |

## Final Deliverables

Create the following Markdown file:

VWO_Complete_Test_Cases.md

The document must include:

1. Application overview.
2. Module-wise functionality.
3. Detailed test cases.
4. Positive and negative scenarios.
5. Combination test scenarios.
6. Module-wise test case count.
7. Priority-wise distribution.
8. Test coverage summary.
9. Identified risks and gaps.
10. Pending areas requiring clarification.

## Execution Guidelines

- Start with application exploration.
- Generate test cases module by module.
- Complete one module before moving to the next.
- Maintain unique test case IDs.
- Avoid duplicate scenarios.
- Validate expected results against actual application behavior.
- Do not skip any accessible functionality.
- Do not stop after generating basic test cases.
- Save progress and update the Markdown document throughout execution.

## Final Instruction

Begin by exploring https://app.vwo.com/.

Identify all accessible modules and prepare comprehensive, professional QA test cases using the above CLEAR framework.

Do not claim that a module or feature has been tested unless it has actually been explored and verified.