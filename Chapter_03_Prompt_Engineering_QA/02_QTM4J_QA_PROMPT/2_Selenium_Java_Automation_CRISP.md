# QTM4J Selenium Java Automation – CRISP Framework

## Objective

Develop reliable, reusable, and maintainable Selenium Java automation scripts for QTM4J application functionality using the existing automation framework.

# CRISP Framework

## C – Context

I am working as a QA Automation Engineer on QTM4J (QMetry Test Management for Jira).

The objective is to automate the specified functionality using Selenium WebDriver with Java, following the existing project architecture and coding standards.

**Application Details:**

- Application URL: `<url>`
- Application Name: QTM4J
- Module Name: `<module_name>`
- Feature Name: `<feature_name>`
- Test Scenario: `<test_scenario>`
- Requirement: `<requirement>`
- Environment: `<environment>`
- Existing Framework Structure: `<framework_structure>`
- Existing Page Class: `<page_class>`
- Existing Test Class: `<test_class>`

**Technology Stack:**

- Programming Language: Java
- UI Automation: Selenium WebDriver
- Test Framework: TestNG
- Build Tool: Maven
- Design Pattern: Page Object Model (POM)
- Version Control: Git

Understand the existing framework before suggesting or implementing any changes.

## R – Role

Act as a Senior QA Automation Engineer with 4+ years of experience in:

- Selenium WebDriver.
- Java programming.
- TestNG framework.
- Maven build management.
- Page Object Model.
- Data-driven testing.
- UI automation.
- Regression automation.
- Jenkins CI/CD integration.
- Debugging and automation maintenance.

You are responsible for providing production-quality automation code that follows the existing project conventions.

## I – Instructions

Follow these implementation instructions:

**1. Requirement Analysis**

- Understand the supplied test scenario.
- Identify the expected UI behavior.
- Identify the required test data and preconditions.
- Identify dependencies and related workflows.

**2. Locator Identification**

- Identify stable and unique element locators.
- Prefer ID, name, CSS selectors, and reliable XPath.
- Avoid fragile absolute XPath.
- Keep locators inside the appropriate Page Object class.

**3. Page Object Model Implementation**

- Create or update the required Page Object class.
- Keep locators and page actions separate from test methods.
- Create reusable methods for common operations.
- Avoid duplicate code.

**4. Selenium Implementation**

- Use appropriate WebDriver interactions.
- Implement explicit waits for dynamic elements.
- Handle dropdowns, alerts, frames, and dynamic elements where required.
- Handle loading indicators and synchronization.
- Avoid unnecessary Thread.sleep().

**5. TestNG Implementation**

- Use appropriate TestNG annotations.
- Implement meaningful assertions.
- Use data providers when multiple test data sets are required.
- Maintain clear test method names.
- Add appropriate test grouping and dependencies where needed.

**6. Framework Integration**

- Reuse existing utility methods.
- Follow the existing configuration and test data approach.
- Maintain compatibility with the current Maven project.
- Avoid adding unnecessary dependencies.
- Follow existing logging and reporting standards.

**7. Exception Handling**

- Handle expected Selenium exceptions appropriately.
- Provide useful failure messages.
- Capture screenshots on test failure if supported by the framework.
- Do not suppress unexpected exceptions.

## S – Specificity

Follow these technical and quality requirements:

- Use Java with Selenium WebDriver.
- Follow Page Object Model architecture.
- Use TestNG for test execution.
- Use Maven for dependency and build management.
- Prefer explicit waits over fixed delays.
- Use meaningful class, method, and variable names.
- Keep test methods independent wherever possible.
- Avoid hardcoded URLs, credentials, and test data.
- Use existing framework utilities instead of creating duplicate implementations.
- Ensure locators are maintainable.
- Ensure assertions validate actual application behavior.
- Do not invent classes, methods, or locators that are not available in the supplied project.

If source code or framework details are missing, ask for the relevant files before proposing changes that depend on them.

## P – Parameters

Use the following parameters when generating the automation solution:

| Parameter | Value |
|---|---|
| Application URL | `<url>` |
| Module Name | `<module_name>` |
| Feature Name | `<feature_name>` |
| Test Scenario | `<test_scenario>` |
| Programming Language | Java |
| Automation Tool | Selenium WebDriver |
| Test Framework | TestNG |
| Build Tool | Maven |
| Design Pattern | POM |
| Test Data Source | `<test_data_source>` |
| Browser | `<browser>` |
| Existing Framework | `<framework_details>` |

# Expected Output

Provide the solution in the following order:

### 1. Automation Approach

Explain how the given scenario should be automated.

### 2. Required Framework Changes

Identify which existing classes or files need modification.

### 3. Page Object Class

Provide the required locators and reusable page methods.

### 4. Test Class

Provide the complete TestNG test implementation.

### 5. Test Data

Explain the required test data and how it should be managed.

### 6. Execution Instructions

Provide the relevant Maven command to execute the test.

### 7. Expected Results

Explain the expected behavior and assertions.

### 8. Error Handling

Identify possible failures and debugging suggestions.

# Final Validation Checklist

- [ ] Requirement is understood.
- [ ] Existing framework structure is followed.
- [ ] Locators are stable and maintainable.
- [ ] POM design is followed.
- [ ] Reusable methods are implemented.
- [ ] Explicit waits are used appropriately.
- [ ] TestNG assertions are included.
- [ ] Test data is handled correctly.
- [ ] Exception handling is appropriate.
- [ ] Code follows Java coding standards.
- [ ] Maven compilation and execution are considered.
- [ ] Existing automation functionality is not broken.

# Final Deliverable

Provide clean, reusable, maintainable Selenium Java automation code that integrates with the existing QTM4J automation framework.

The implementation should be suitable for regression automation and future maintenance.