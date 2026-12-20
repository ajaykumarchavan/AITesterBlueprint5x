# QTM4J Test Case Creation – CLEAR Framework

## Objective

Create detailed, reusable, and comprehensive test cases for QMetry Test Management for Jira (QTM4J) using the CLEAR prompt engineering framework.

# CLEAR Framework

## C – Context

I am working as a QA Engineer on the QTM4J application.

The objective is to analyze the given requirement and identify all possible test scenarios for the specified module or functionality.

Application details:

- Application URL: `<url>`
- Application Name: QMetry Test Management for Jira (QTM4J)
- Module Name: `<module_name>`
- Feature Name: `<feature_name>`
- Requirement / User Story: `<requirement>`
- Environment: `<environment>`
- User Role: `<user_role>`
- Testing Type: `<functional/regression/sanity>`

Understand the existing functionality, business requirements, dependencies, and expected application behavior before generating test cases.

## L – Length

Generate sufficiently detailed test cases covering all relevant scenarios.

The test cases must include:

1. Positive test scenarios.
2. Negative test scenarios.
3. Boundary value scenarios.
4. Mandatory field validations.
5. Optional field validations.
6. UI and functional validations.
7. Permission-based scenarios.
8. Integration scenarios.
9. Regression scenarios.
10. Error handling and exception scenarios.

Provide detailed execution steps without unnecessary explanations.

Do not limit the number of test cases arbitrarily. Generate the number required for complete requirement coverage.

## E – Examples

Use the following examples as guidance for test case design.

**Example 1: Positive Scenario**

Scenario: Verify that a user can successfully create a test case.

Expected validation:

- User opens the Test Case module.
- User enters valid test case details.
- User saves the test case.
- Application successfully creates the test case.
- Newly created test case is displayed correctly.

**Example 2: Negative Scenario**

Scenario: Verify test case creation without entering mandatory fields.

Expected validation:

- User opens the test case creation page.
- User leaves mandatory fields empty.
- User attempts to save the test case.
- Application displays appropriate validation messages.
- Test case is not created.

Use these examples as a reference and generate scenarios according to the actual requirement.

## A – Audience

Prepare the output for:

- Manual QA Engineers executing test cases.
- QA Automation Engineers converting scenarios into automation scripts.
- Developers understanding expected application behavior.
- QA Leads reviewing test coverage and test quality.

Use professional QA terminology, simple language, and clear execution steps.

Ensure that test cases are understandable even to someone who has not previously worked on the specified feature.

## R – Role

Act as a Senior QA Engineer with 4+ years of experience in:

- QTM4J Test Management.
- Functional Testing.
- Regression Testing.
- Test Case Design.
- Requirement Analysis.
- Jira Defect Management.
- UI Validation.
- Agile and Scrum methodologies.

Apply practical QA knowledge to identify missing scenarios, edge cases, and potential defects.

# Expected Output Format

Generate the test cases using this table:

| Test Case ID | Test Scenario | Preconditions | Test Steps | Test Data | Expected Result | Priority | Test Type |
|---|---|---|---|---|---|---|---|

# Additional Requirements

1. Map test scenarios to the supplied requirements.
2. Identify missing or unclear requirements.
3. Avoid duplicate test cases.
4. Use meaningful test scenario names.
5. Keep test cases independent and reusable.
6. Do not invent unsupported application functionality.
7. Clearly distinguish assumptions from confirmed requirements.

# Final Validation Checklist

- [ ] All functional requirements are covered.
- [ ] Positive scenarios are included.
- [ ] Negative scenarios are included.
- [ ] Boundary and edge cases are included.
- [ ] Mandatory and optional fields are validated.
- [ ] Expected results are clear.
- [ ] Duplicate scenarios are removed.
- [ ] Regression impact is considered.
- [ ] Missing requirements are highlighted.

# Final Deliverable

Provide a complete QTM4J test case suite with detailed steps, test data, expected results, and requirement coverage.

The output must be suitable for QA review, manual execution, and future Selenium automation.