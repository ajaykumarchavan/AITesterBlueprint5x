# 🤖 AI Tester Blueprint 5x

[![AI Tester Blueprint 5x course roadmap, from prompts and skills to AI agents for QA](images/ai-tester-blueprint-5x-hero.png)](#-roadmap)

Hands-on course material from **The Testing Academy** for testers moving into AI: build Agent Skills that do real QA work, learn how the LLMs behind them behave, write better prompts, and practise the Python you need to automate it all.

This is my own working copy of the course: notes, prompts and practice code, one chapter at a time.

---

## 📑 Table of Contents

- [Roadmap](#-roadmap)
- [Chapters at a glance](#-chapters-at-a-glance)
- [Project structure](#-project-structure)
- [Getting started](#-getting-started)
- [Chapters](#-chapters)
  - [00 · Agent Skill Basics](#00--agent-skill-basics)
  - [01 · LLM Fundamentals](#01--llm-fundamentals)
  - [02 · Prompt Engineering: RICE-POT](#02--prompt-engineering-rice-pot)
  - [03 · Prompt Frameworks for QA](#03--prompt-frameworks-for-qa)
  - [03.1 · Reusable QA Prompt Templates](#031--reusable-qa-prompt-templates)
  - [03.2 · Context Files](#032--context-files)
  - [03.3 · QTM4J QA Prompts](#033--qtm4j-qa-prompts)
  - [04 · Jira Test Plan AI Agent (vibe-coded app)](#04--jira-test-plan-ai-agent-vibe-coded-app)
  - [07 · Python programming](#07--python-programming)
    - [Exercises 1–55 · Basics, operators, conditions and match](#basics-operators-conditions-and-match)
    - [Exercises 56–97 · Loops, functions, decorators and lists](#loops-functions-decorators-and-lists)
    - [Exercises 98–121 · Tuples, sets, dictionaries and classes](#tuples-sets-dictionaries-and-classes)
    - [Exercises 122–160 · Object-oriented programming and exceptions](#object-oriented-programming-and-exceptions)
- [Learnings](#-learnings)

---

## 🗺️ Roadmap

```mermaid
flowchart LR
    C0["Ch 00 · Agent Skills<br/>SKILL.md basics + advanced"] --> C1["Ch 01 · LLM Fundamentals<br/>one HTML guide"]
    C1 --> C2["Ch 02 · Prompt Engineering<br/>RICE-POT template"]
    C2 --> C3["Ch 03 · Prompt Frameworks for QA<br/>STAR, CLEAR, CRISP"]
    C3 --> C31["Ch 03.1 · Reusable Templates<br/>6 fill-in-the-blank prompts"]
    C31 --> C32["Ch 03.2 · Context Files<br/>project, feature, testing, constraints"]
    C32 --> C33["Ch 03.3 · QTM4J Prompts<br/>test cases, automation, defects, reports"]
    C33 --> C4["Ch 04 · Jira Test Plan AI Agent<br/>React + Express app on Vercel"]
    C4 --> C7["Ch 07 · Python programming<br/>basics to OOP and exceptions<br/>160 practice scripts"]

    classDef done fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20
    class C0,C1,C2,C3,C31,C32,C33,C4,C7 done
```

---

## 📚 Chapters at a glance

| # | Chapter | What you build or learn | Format | Status |
|:-:|:--------|:------------------------|:-------|:------:|
| 00 | [Agent Skill Basics](Chapter_00_SKILL_Basics/) | A basic and an advanced test-plan skill (Jira ticket -> reviewed test plan) | `SKILL.md` + references + scripts | ✅ |
| 01 | [LLM Fundamentals](Chapter_01_LLM_Basics/) | Plain-words lessons on tokens, temperature, context, RAG, MCP, agents and testing LLM output | Single-file HTML guide | ✅ |
| 02 | [Prompt Engineering](Chapter_02_Prompt_Engineering/RICE_POT/) | The RICE-POT prompt structure and a blank template to start your own prompt | Template (Markdown) | ✅ |
| 03 | [Prompt Frameworks for QA](Chapter_03_Prompt_Engineering_QA/) | Three prompt frameworks for the VWO login page: STAR -> test plan, CLEAR -> test cases, CRISP -> bug report | Prompts (Markdown) + Word outputs | ✅ |
| 03.1 | [Reusable QA Prompt Templates](Chapter_03_Prompt_Engineering_QA/01_reuse_template/) | Six fill-in-the-blank prompts: basic, PRD-based, API, negative, security and regression test cases | Prompt templates (Markdown) | ✅ |
| 03.2 | [Context Files](Chapter_03_Prompt_Engineering_QA/00_context_vwo/) | Four context files (project, feature, testing, constraints) you fill once and paste above any prompt | Context templates (Markdown) | ✅ |
| 03.3 | [QTM4J QA Prompts](Chapter_03_Prompt_Engineering_QA/02_QTM4J_QA_PROMPT/) | Five prompts for QMetry Test Management for Jira: test cases, Selenium automation, API / data / UI validation, defect analysis and test reports | Prompts (Markdown) | ✅ |
| 04 | [Jira Test Plan AI Agent](Chapter_04_AI_Agents_Basics/VIBE_CODING/) | A web app vibe-coded from a RICE-POT prompt: enter a Jira ID, get a test plan built on the template | React + Express + Groq / Ollama, on Vercel | ✅ |
| 07 | [Python programming](#07--python-programming) | 160 practice scripts, from Hello World to OOP and exception handling, with illustrated guides | Python scripts + [learnings](learnings/) | ✅ |

✅ ready to use

---

## 🌳 Project structure

```
AITesterBlueprint5X/
├── Chapter_00_SKILL_Basics/
│   ├── 00_Basics_skills/
│   │   ├── testplan-creater-skill/          # basic skill: template inline in SKILL.md
│   │   └── testcase-creater-skill/          # test case skill
│   ├── 01_Advance_skills/
│   │   └── testplan-creater-skill/          # advanced skill: Jira -> gap analysis -> plan
│   │       ├── SKILL.md
│   │       ├── references/                  # requirement-checklist.md, test-plan-template.md
│   │       ├── scripts/fetch-jira.sh        # Jira REST fetch
│   │       └── misc/                        # company logo, company details, figma design
│   └── output/                              # sample VWO-1 test plan (HTML + PDF)
├── Chapter_01_LLM_Basics/
│   └── LLM_Fundamentals.html                # open in any browser
├── Chapter_02_Prompt_Engineering/
│   └── RICE_POT/
│       ├── Template_RICE_POT/               # blank RICE-POT template
│       └── SeleniumFramework/               # framework generated from a RICE-POT prompt
├── Chapter_03_Prompt_Engineering_QA/
│   ├── STAR.md                              # Situation, Task, Action, Result -> test plan
│   ├── Template.md                          # test plan table of contents the STAR prompt fills
│   ├── CLEAR.md                             # Context, Limits, Examples, Action, Review -> test cases
│   ├── CLEAR_Wingify_TestCases.md           # CLEAR prompt for Wingify test cases
│   ├── CRISP.md                             # Context, Role, Instructions, Style, Parameters -> bug report
│   ├── 00_context_vwo/                      # context files pasted above any prompt
│   ├── 01_reuse_template/                   # 6 fill-in-the-blank QA prompts
│   ├── 02_QTM4J_QA_PROMPT/                  # 5 QTM4J prompts (CLEAR, CRISP, RICE-POT, STAR)
│   └── output/                              # Markdown + Word outputs of the prompts
├── Chapter_04_AI_Agents_Basics/VIBE_CODING/
│   ├── 01_Intelligent_Test _Planning_AIAgent/
│   │   ├── 00_design/image.png              # wireframe
│   │   ├── 01_plan/                         # TestPlan_template.md, RICE_POT_Framework.md
│   │   └── 02_Implementation/               # the app (see its README)
│   │       ├── prompt_TestPlan_Creator.md   # RICE-POT prompt the app was built from
│   │       ├── api/index.js                 # Vercel serverless entry
│   │       ├── src/backend/                 # Express server + template
│   │       └── src/frontend/                # React + Vite UI
│   ├── 02_Test_Strategy_Builder_AIAgent/    # next agent
│   └── 03_Test_Case _Creation_AIAgent/      # next agent
├── Chapter_07_Python_Programming/           # Python exercises grouped by topic
│   ├── ex_00_CodingPractice/                # FizzBuzz, grades, leap year, triangle, swap, factorial, max, frequency
│   ├── ex_01_Python_Basics/                 # 1–4   · Hello World, comments, print
│   ├── ex_02_UV_VirtualEnv_Py3.15/          # uv and virtual environments
│   ├── ex_03_Keyword_Identifier/            # 5–15  · keywords, variables, identifiers, BODMAS
│   ├── ex_04_Literals/                      # literals, strings, input, divmod
│   ├── ex_05_Practice_Code/                 # multiplication table, leap year
│   ├── ex_06_Operator/                      # 36–48 · arithmetic, comparison, logical, power, ternary
│   ├── ex_07_Conditions/                    # if / elif / else
│   ├── ex_08_Match/                         # 53–55 · match statement
│   ├── ex_09_Loops/                         # 56–66 · for, while, break, continue, pass
│   ├── ex_10_Functions/                     # 67–80 · functions, built-ins, defaults, multiple returns
│   ├── ex_11_Functions_Scope/               # 81–83 · variable scope
│   ├── ex_12_Decorator_Python/              # 84–89 · decorators, timing, multiple decorators
│   ├── ex_13_Lambda_Exp/                    # 90–93 · lambda expressions
│   ├── ex_14_LIST/                          # 94–97 · list methods
│   ├── ex_15_Tuple/                         # 98–101 · tuples
│   ├── ex_16_SET/                           # 102–107 · sets and frozenset
│   ├── ex_17_DICT/                          # 108–112 · dictionaries
│   ├── ex_18_OOPs_Basic_Class_Object/       # 113–114 · classes and objects
│   ├── ex_19_OOPs_Constructor/              # 115–121 · constructors
│   ├── ex_20_Instance_Variable/             # 121 · instance variables
│   ├── ex_21_OOPs_Encapsulation/            # 122–126 · encapsulation
│   ├── ex_22_OOPs_Inheritance/              # 127–132 · single, multilevel, multiple, hierarchical, hybrid
│   ├── ex_23_OOPs_Polymorphism/             # 133–137 · polymorphism and overriding
│   ├── ex_24_OOPs_Abstraction/              # 138–142 · abstract classes
│   ├── ex_25_Static/                        # 143–145 · static and non-static members
│   └── ex_26_Exception/                     # 146–160 · try/except/else/finally and raise
├── images/ai-tester-blueprint-5x-hero.png   # README hero banner
├── learnings/                               # worked examples and illustrated Python guides
└── output/                                  # generated test plans (HTML + PDF)
```

---

## 🚀 Getting started

```bash
git clone https://github.com/ajaykumarchavan/AITesterBlueprint5x.git
cd AITesterBlueprint5x

# Chapter 01: no build step, just open the guide
start Chapter_01_LLM_Basics/LLM_Fundamentals.html     # macOS: open, Linux: xdg-open

# Chapter 00: the advanced skill needs Jira credentials in .env (never commit it)
cat > .env <<'EOF'
JIRA_BASE_URL=https://yourco.atlassian.net
JIRA_EMAIL=you@yourco.com
JIRA_TOKEN=your-api-token
EOF

# Chapter 04: needs Node 22+; reads Jira + GROQ_API_KEY from the root .env
cd "Chapter_04_AI_Agents_Basics/VIBE_CODING/01_Intelligent_Test _Planning_AIAgent/02_Implementation"
npm install && npm run dev    # http://localhost:3001

# Chapter 07: run any script from the repo root
python Chapter_07_Python_Programming/ex_00_CodingPractice/a1_FizzBuzz.py
python Chapter_07_Python_Programming/ex_26_Exception/157_Else.py
```

In VS Code, run scripts in the **Terminal** so `input()` prompts work. Press `Ctrl + C` in the terminal to stop a running script. If you use the Code Runner Output panel, use `Ctrl + Alt + M` to stop.

---

## 📖 Chapters

### 00 · Agent Skill Basics

**Concept:** An Agent Skill is a folder with a `SKILL.md` file (YAML frontmatter plus instructions) that teaches an AI agent one repeatable QA job. Here, that job is turning a requirement or a Jira ticket into a test plan that follows the company template.

**Why:** It stops you re-pasting the same long prompt every time: the agent loads your template, checklist and scripts only when the task matches the skill's description.

```mermaid
flowchart TD
    A["Tester: 'Create a test plan for VWO-1'"] --> B["scripts/fetch-jira.sh VWO-1"]
    B --> C["Score ticket against<br/>references/requirement-checklist.md"]
    C --> D{"Gaps found?"}
    D -->|Yes| E["Gaps & Questions for the author"]
    D -->|No| F["Fill references/test-plan-template.md"]
    E --> F
    F --> G["🛑 Human Review Gate"]
    G -->|Approve| H["Test cases / automation may start"]
    G -->|Edit| F

    classDef gate fill:#fff3e0,stroke:#ef6c00,color:#e65100
    class G gate
```

| | [`00_Basics_skills/testplan-creater-skill`](Chapter_00_SKILL_Basics/00_Basics_skills/testplan-creater-skill/SKILL.md) | [`01_Advance_skills/testplan-creater-skill`](Chapter_00_SKILL_Basics/01_Advance_skills/testplan-creater-skill/SKILL.md) |
|:--|:--|:--|
| Input | Requirement text from the user | Jira key (`VWO-1`) or pasted ticket |
| Files | One `SKILL.md`, template inline | `SKILL.md` + `references/` + `scripts/` + `misc/` |
| Gap analysis | No | Yes, against the requirement checklist |
| Ends with | A filled test plan | A draft plus a human review gate |

Sample output: [VWO-1_Test_Plan.pdf](Chapter_00_SKILL_Basics/output/VWO-1_Test_Plan.pdf), [VWO_Login_Dashboard_Test_Plan.pdf](output/VWO_Login_Dashboard_Test_Plan.pdf).

---

### 01 · LLM Fundamentals

**Concept:** [LLM_Fundamentals.html](Chapter_01_LLM_Basics/LLM_Fundamentals.html) is a single-file HTML course that explains how LLMs work in plain words, from "what is a token?" to "how a tester checks LLM output".

**Why:** AI features fail in new ways (made-up facts, different wording every run, instructions hidden in data) that `expected == actual` assertions miss, and you cannot test what you cannot explain.

```mermaid
flowchart LR
    P1["1 · Meet the LLM<br/>tokens, next-token loop"] --> P2["2 · Talk to it<br/>prompts, temperature,<br/>context window, memory"]
    P2 --> P3["3 · Give it tools<br/>RAG, tools & MCP, agents"]
    P3 --> P4["4 · Test it<br/>why LLMs get things wrong,<br/>assertions"]

    classDef part fill:#e3f2fd,stroke:#1565c0,color:#0d47a1
    classDef test fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20
    class P1,P2,P3 part
    class P4 test
```

Open it in any browser, no build step.

---

### 02 · Prompt Engineering: RICE-POT

**Concept:** RICE-POT is a seven-part prompt structure: **R**ole, **I**nstructions, **C**ontext, **E**xample, **P**arameters, **O**utput, **T**one, plus a guardrail block against hallucination. Start your own prompt from the [blank template](Chapter_02_Prompt_Engineering/RICE_POT/Template_RICE_POT/Template_RICEPOT.md).

**Why:** A one-line "write Selenium tests for login" prompt gives you "typical" code with made-up locators. Each RICE-POT block removes a class of mistakes: `[Don't]` rules ban bad practices, Parameters ban invented UI, and Output fixes exactly which files you get.

| Block | What it controls |
|:------|:-----------------|
| R · Role | Who the model acts as (for example a senior QA automation tester) |
| I · Instructions | The rules to follow and the things not to do |
| C · Context | The facts about the app under test |
| E · Example | One filled sample that fixes the shape of the answer |
| P · Parameters | Limits, and what to say when information is missing |
| O · Output | The exact files or format to return |
| T · Tone | How the answer should read |

---

### 03 · Prompt Frameworks for QA

**Concept:** Three prompt frameworks, each matched to one QA document, run against the same VWO login page. [STAR](Chapter_03_Prompt_Engineering_QA/STAR.md) (Situation, Task, Action, Result) produces a test plan, [CLEAR](Chapter_03_Prompt_Engineering_QA/CLEAR.md) (Context, Limits, Examples, Action, Review) produces test cases, and [CRISP](Chapter_03_Prompt_Engineering_QA/CRISP.md) (Context, Role, Instructions, Style, Parameters) produces a bug report.

**Why:** Each QA document fails in its own way: a plan drifts into invented rules, test cases drift in format, a bug report mixes what was seen with what was guessed. Each framework has a slot that blocks that failure.

```mermaid
flowchart LR
    R["VWO login requirements"] --> S["STAR<br/>Situation · Task · Action · Result"]
    R --> C["CLEAR<br/>Context · Limits · Examples · Action · Review"]
    R --> K["CRISP<br/>Context · Role · Instructions · Style · Parameters"]
    S --> SO["Test plan"]
    C --> CO["Test cases"]
    K --> KO["Bug report"]
    SO --> G["🛑 Review: every unknown<br/>goes to the Product Owner"]
    CO --> G
    KO --> G

    classDef gate fill:#fff3e0,stroke:#ef6c00,color:#e65100
    class G gate
```

| Framework | Output in this chapter |
|:----------|:-----------------------|
| STAR | [Test plan](Chapter_03_Prompt_Engineering_QA/output/VWO_Login_Functional_Test_Plan.md) ([.docx](Chapter_03_Prompt_Engineering_QA/output/VWO_Login_Functional_Test_Plan.docx)), follows [Template.md](Chapter_03_Prompt_Engineering_QA/Template.md) |
| CLEAR | [Test cases (.docx)](Chapter_03_Prompt_Engineering_QA/output/CLEAR.docx), plus [Wingify test cases (.docx)](Chapter_03_Prompt_Engineering_QA/output/CLEAR_Wingify_TestCases.docx) |
| CRISP | [Bug report (.docx)](Chapter_03_Prompt_Engineering_QA/output/CRISP.docx) |

---

### 03.1 · Reusable QA Prompt Templates

**Concept:** [01_reuse_template/](Chapter_03_Prompt_Engineering_QA/01_reuse_template/) holds six short prompts you fill in and reuse. Each has a role, a task, constraints and a fixed output table.

| # | Template | Use it for |
|:-:|:---------|:-----------|
| 1 | [Basic TC Gen](Chapter_03_Prompt_Engineering_QA/01_reuse_template/Template1_Basic_TC_Gen.md) | A few requirements -> basic test cases |
| 2 | [PRD TC Comprehensive](Chapter_03_Prompt_Engineering_QA/01_reuse_template/Template2_PRD_TC_Comprehensive.md) | A PRD -> functional, negative, boundary and edge cases |
| 3 | [API Test Gen](Chapter_03_Prompt_Engineering_QA/01_reuse_template/Template3_APITest_Gen.md) | API docs -> status-code based tests |
| 4 | [Negative TC](Chapter_03_Prompt_Engineering_QA/01_reuse_template/Template4_Negative_TC.md) | Negative cases only |
| 5 | [Security TC](Chapter_03_Prompt_Engineering_QA/01_reuse_template/Template5_Security_TC.md) | Security checks for auth or user input |
| 6 | [Regression Suite](Chapter_03_Prompt_Engineering_QA/01_reuse_template/Template6_Regression_Test_Suite.md) | A regression suite before release |

**Gotcha:** not every template says what to do when information is missing. Paste the context constraints below above them, or add a "Not specified" rule to CONSTRAINTS.

---

### 03.2 · Context Files

**Concept:** [00_context_vwo/](Chapter_03_Prompt_Engineering_QA/00_context_vwo/) splits everything the model needs to know into four files you fill once per project and paste above any prompt: [project](Chapter_03_Prompt_Engineering_QA/00_context_vwo/context_project.md) (app, tech stack, URLs), [feature](Chapter_03_Prompt_Engineering_QA/00_context_vwo/context_feature.md) (stories, criteria, rules), [testing](Chapter_03_Prompt_Engineering_QA/00_context_vwo/context_testing.md) (scope, data, environment) and [constraints](Chapter_03_Prompt_Engineering_QA/00_context_vwo/context_constraints.md) (MUST / MUST NOT rules).

```mermaid
flowchart TD
    P["context_project.md"] --> S["Stacked context"]
    F["context_feature.md"] --> S
    T["context_testing.md"] --> S
    C["context_constraints.md"] --> S
    S --> X["+ any task prompt<br/>03.1 template, STAR, CLEAR, CRISP"]
    X --> O["Output marked with<br/>[NEEDS CLARIFICATION] / [ASSUMPTION]"]
```

**Gotcha:** sample rows in a blank template look real. Delete any row you did not fill, or the model will treat it as a requirement.

---

### 03.3 · QTM4J QA Prompts

**Concept:** [02_QTM4J_QA_PROMPT/](Chapter_03_Prompt_Engineering_QA/02_QTM4J_QA_PROMPT/) has five prompts for QMetry Test Management for Jira (QTM4J), each built on one of the frameworks above.

| # | Prompt | Framework |
|:-:|:-------|:----------|
| 1 | [Test case creation](Chapter_03_Prompt_Engineering_QA/02_QTM4J_QA_PROMPT/1_Test_Case_Creation_CLEAR.md) | CLEAR |
| 2 | [Selenium Java automation](Chapter_03_Prompt_Engineering_QA/02_QTM4J_QA_PROMPT/2_Selenium_Java_Automation_CRISP.md) | CRISP |
| 3 | [API, data and UI validation](Chapter_03_Prompt_Engineering_QA/02_QTM4J_QA_PROMPT/3_API_Data_UI_Validation_RICE_POT.md) | RICE-POT |
| 4 | [Jira defect analysis](Chapter_03_Prompt_Engineering_QA/02_QTM4J_QA_PROMPT/4_Jira_Defect_Analysis_STAR.md) | STAR |
| 5 | [Test report and POC validation](Chapter_03_Prompt_Engineering_QA/02_QTM4J_QA_PROMPT/5_Test_Report_POC_Validation_CLEAR_RICE_POT.md) | CLEAR + RICE-POT |

---

### 04 · Jira Test Plan AI Agent (vibe-coded app)

**Concept:** A small web app built from one RICE-POT prompt ([prompt_TestPlan_Creator.md](<Chapter_04_AI_Agents_Basics/VIBE_CODING/01_Intelligent_Test _Planning_AIAgent/02_Implementation/prompt_TestPlan_Creator.md>)), a wireframe and a template ([TestPlan_template.md](<Chapter_04_AI_Agents_Basics/VIBE_CODING/01_Intelligent_Test _Planning_AIAgent/01_plan/TestPlan_template.md>)). You type a Jira ID, the backend reads the issue (read-only), Groq or Ollama fills the template, and the plan appears in the browser.

**Why:** Chapters 00 to 03 give the model good prompts by hand. This chapter wraps the same idea in an app, so a tester only types a Jira key and gets a draft plan with the same sections every time.

```mermaid
sequenceDiagram
    participant U as Tester (browser)
    participant A as Express API
    participant J as Jira Cloud
    participant L as Groq / Ollama
    U->>A: Jira issue key
    A->>J: GET issue (read-only)
    J-->>A: summary, description, acceptance criteria
    A->>L: template + issue, temperature 0
    L-->>A: filled test plan (Markdown)
    A-->>U: plan shown in the UI
```

| Piece | Where |
|:------|:------|
| Frontend | `src/frontend` (React + Vite) |
| Backend | `src/backend` (Express) |
| Config | Nearest parent `.env`: `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`, `GROQ_API_KEY`; Ollama needs no key |
| Deploy | `vercel.json` + `api/index.js` |

**Gotcha:** output quality depends on the chosen LLM, so every plan is a draft for a human to review. Full setup is in the [app README](<Chapter_04_AI_Agents_Basics/VIBE_CODING/01_Intelligent_Test _Planning_AIAgent/02_Implementation/README.md>).

---

### 07 · Python programming

Start with [Hello World](Chapter_07_Python_Programming/ex_01_Python_Basics/01_HelloWorld.py), then move through each folder in order. The scripts are numbered 1 to 160 so you can follow the course lecture by lecture. The [coding practice](Chapter_07_Python_Programming/ex_00_CodingPractice/) folder has small interview-style tasks.

Use the two guides below to predict what each loop will print and check your answer.

| [`pass` vs `continue`](learnings/2026-12-12-python-pass-vs-continue.md) | [Using `break`](learnings/2026-12-12-python-break.md) |
|:---:|:---:|
| [![When the loop reaches 2, pass lets it print all three numbers and continue skips 2.](learnings/images/python-pass-vs-continue.webp)](learnings/2026-12-12-python-pass-vs-continue.md) | [![Login passes, checkout fails, and break ends the loop before logout.](learnings/images/python-break.webp)](learnings/2026-12-12-python-break.md) |

#### Basics, operators, conditions and match

| Folder | Topics |
|:-------|:-------|
| [ex_01_Python_Basics](Chapter_07_Python_Programming/ex_01_Python_Basics/) | Hello World, comments, `print` |
| [ex_02_UV_VirtualEnv_Py3.15](Chapter_07_Python_Programming/ex_02_UV_VirtualEnv_Py3.15/) | `uv` and virtual environments |
| [ex_03_Keyword_Identifier](Chapter_07_Python_Programming/ex_03_Keyword_Identifier/) | Keywords, variables, identifiers, BODMAS |
| [ex_04_Literals](Chapter_07_Python_Programming/ex_04_Literals/) | Literals, strings, user input, `divmod` |
| [ex_05_Practice_Code](Chapter_07_Python_Programming/ex_05_Practice_Code/) | Multiplication table, leap year |
| [ex_06_Operator](Chapter_07_Python_Programming/ex_06_Operator/) | Arithmetic, comparison, logical, power and ternary operators |
| [ex_07_Conditions](Chapter_07_Python_Programming/ex_07_Conditions/) | `if` / `elif` / `else`, maximum of three numbers |
| [ex_08_Match](Chapter_07_Python_Programming/ex_08_Match/) | `match` statement |
| [ex_00_CodingPractice](Chapter_07_Python_Programming/ex_00_CodingPractice/) | FizzBuzz, grade calculator, leap year, triangle, swap, factorial, maximum, frequency |

#### Loops, functions, decorators and lists

For exercises **56–97**, open a folder to browse the topic or an illustration to open the script.

| [56–66 · Loops](Chapter_07_Python_Programming/ex_09_Loops/) | [67–83 · Functions and scope](Chapter_07_Python_Programming/ex_10_Functions/) |
|:---:|:---:|
| `for`, `while`, `break`, `continue`, `pass` | Built-in functions, default parameters, multiple returns, [variable scope](Chapter_07_Python_Programming/ex_11_Functions_Scope/) |

| [84–89 · Decorators](Chapter_07_Python_Programming/ex_12_Decorator_Python/) | [90–93 · Lambda expressions](Chapter_07_Python_Programming/ex_13_Lambda_Exp/) |
|:---:|:---:|
| [![A decorator prints a message before the UI test and another after it.](learnings/images/python-ui-decorator.webp)](Chapter_07_Python_Programming/ex_12_Decorator_Python/84_decor.py) | [![Tripling the number 3 gives 9. Tripling the string "3" gives "333".](learnings/images/python-lambda.webp)](Chapter_07_Python_Programming/ex_13_Lambda_Exp/90_Lambda_Exp.py) |
| How does the wrapper replace the [calls without a decorator in 87](<Chapter_07_Python_Programming/ex_12_Decorator_Python/87_NO(Without)_Decor.py>)? | Why does the same lambda give `9` for a number and `333` for a string? |

| [94–97 · Lists](Chapter_07_Python_Programming/ex_14_LIST/) |
|:---:|
| [![Calling pop() returns 25 and leaves 1, 4, 9 and 16 in the list.](learnings/images/python-list-pop.webp)](Chapter_07_Python_Programming/ex_14_LIST/96_List_Advance.py) |
| After `pop()` returns `25`, what will `pop(1)` return? |

The [Python list cheat sheet](learnings/2026-12-13-python-list-cheat-sheet.md) shows what each of the 11 list methods returns and how it affects the original list.

#### Tuples, sets, dictionaries and classes

| [98–101 · Tuples](Chapter_07_Python_Programming/ex_15_Tuple/) | [102–107 · Sets](Chapter_07_Python_Programming/ex_16_SET/) |
|:---:|:---:|
| [![A list and a tuple both hold 1, 2 and 3. Only the list allows item assignment.](learnings/images/python-tuple.webp)](Chapter_07_Python_Programming/ex_15_Tuple/101_List_Tuple.py) | [![The intersection of {1, 2, 3} and {3, 4, 5} is {3}.](learnings/images/python-set-intersection.webp)](Chapter_07_Python_Programming/ex_16_SET/104_Set_Fn.py) |
| Why does replacing the first item raise `TypeError` for a tuple? | How do the results of `a - b` and `b - a` differ? |

| [108–112 · Dictionaries](Chapter_07_Python_Programming/ex_17_DICT/) | [113–114 · Classes and objects](Chapter_07_Python_Programming/ex_18_OOPs_Basic_Class_Object/) |
|:---:|:---:|
| [![In automation, the letters a, t and o each occur twice.](learnings/images/python-character-counts.webp)](Chapter_07_Python_Programming/ex_17_DICT/112_IQ.py) | [![Calling Dog() creates the dog object that chow refers to.](learnings/images/python-class-object.webp)](Chapter_07_Python_Programming/ex_18_OOPs_Basic_Class_Object/114_Dog.py) |
| What does `get()` return each time the loop sees `a`? | Add `chow.bark()`. Why does it print `Barking` and then `None`? |

#### Object-oriented programming and exceptions

| [115–121 · Constructors](Chapter_07_Python_Programming/ex_19_OOPs_Constructor/) | [121 · Instance variables](Chapter_07_Python_Programming/ex_20_Instance_Variable/) |
|:---:|:---:|
| [![Two Baby objects store different names. b.name is gugu and b2.name is sema.](learnings/images/python-constructor.webp)](Chapter_07_Python_Programming/ex_19_OOPs_Constructor/120_Baby.py) | [![When the instance has no b of its own, self.b reads the class variable Person.b, which is 11.](learnings/images/python-class-variable.webp)](Chapter_07_Python_Programming/ex_20_Instance_Variable/121_IV.py) |
| Which line gives each object its own name? | Why can both methods read `self.b` while only one can read its local variable? See the [variable scope guide](learnings/2026-12-19-python-global-vs-instance-vs-local-variables.md). |

| [122–126 · Encapsulation](Chapter_07_Python_Programming/ex_21_OOPs_Encapsulation/) | [127–132 · Inheritance](Chapter_07_Python_Programming/ex_22_OOPs_Inheritance/) |
|:---:|:---:|
| [![The bank account starts at 100. A deposit of 100 brings the balance to 200.](learnings/images/python-encapsulation.webp)](Chapter_07_Python_Programming/ex_21_OOPs_Encapsulation/125_Bank.py) | [![LoginTest and SignupTest both inherit setup() from BaseTest.](learnings/images/python-inheritance.webp)](Chapter_07_Python_Programming/ex_22_OOPs_Inheritance/131_Hierarchical_Inheritance.py) |
| Compare [the bad version](Chapter_07_Python_Programming/ex_21_OOPs_Encapsulation/123_Encap_Bad.py) with [the good one](Chapter_07_Python_Programming/ex_21_OOPs_Encapsulation/124_Encap_Good.py). What does the good one hide? | Why does `Setup from BaseTest` print twice while each test prints its own message? |

| [130 · Method resolution order](Chapter_07_Python_Programming/ex_22_OOPs_Inheritance/130_Multiple_Inheritance_Diamond_Problem.py) | [133–137 · Polymorphism](Chapter_07_Python_Programming/ex_23_OOPs_Polymorphism/) |
|:---:|:---:|
| [![For Child(Father2, Father1), self.money() finds Father2 first and prints F2 Money.](learnings/images/python-method-resolution.webp)](Chapter_07_Python_Programming/ex_22_OOPs_Inheritance/130_Multiple_Inheritance_Diamond_Problem.py) | [![Both say_name() calls print 2, followed by a greeting.](learnings/images/python-say-name.webp)](Chapter_07_Python_Programming/ex_23_OOPs_Polymorphism/134_Method_Overload_Not_Support.py) |
| Swap the parent classes and predict the output, then print `Child.__mro__` to check. | Why does Python not support method overloading? The second definition replaces the first. |

| [138–142 · Abstraction](Chapter_07_Python_Programming/ex_24_OOPs_Abstraction/) | [143–145 · Static and class members](Chapter_07_Python_Programming/ex_25_Static/) |
|:---:|:---:|
| [![tesla.drive() calls start(), setGear() and stop() in order.](learnings/images/python-car-abstraction.webp)](Chapter_07_Python_Programming/ex_24_OOPs_Abstraction/142_Car_real.py) | [![Amit and Lucky have different names and share the course AITB5x.](learnings/images/python-shared-course.webp)](Chapter_07_Python_Programming/ex_25_Static/143_Static.py) |
| Which methods must a concrete class implement? | Why does `s1.courseName = "Python Basics"` not change what the class variable prints? |

The [class, static, instance and global variables guide](learnings/2026-12-20-python-class-static-instance-global-variables.md) explains the difference with a runnable example.

| [146–157 · Handling exceptions](Chapter_07_Python_Programming/ex_26_Exception/) | [158–160 · Raising exceptions](Chapter_07_Python_Programming/ex_26_Exception/) |
|:---:|:---:|
| [![Dividing 10 by 2 prints 5.0 and dividing 10 by 0 prints Div Error. Both paths run finally.](learnings/images/python-else-finally.webp)](Chapter_07_Python_Programming/ex_26_Exception/157_Else.py) | [![The login example returns Welcome Admin for admin and raises an exception for pramod.](learnings/images/python-raise-login.webp)](Chapter_07_Python_Programming/ex_26_Exception/158_Raise.py) |
| Run [157](Chapter_07_Python_Programming/ex_26_Exception/157_Else.py) with `10` and `2`, then with `10` and `0`. Which run reaches `else`? | Why does the script stop before it prints `Welcome Admin` for the wrong user? |

**Practice reading errors** · Run [146](Chapter_07_Python_Programming/ex_26_Exception/146_Exception.py) and compare its traceback with [147](Chapter_07_Python_Programming/ex_26_Exception/147_Exception_With_Try_Except.py), which catches the error and prints a message. Then try entering `abc` at the first prompt in [148](Chapter_07_Python_Programming/ex_26_Exception/148_IQ.py) and [149](Chapter_07_Python_Programming/ex_26_Exception/149_IQ.py) and see where the `ValueError` is raised.

---

## 🧠 Learnings

[learnings/](learnings/) collects worked examples from the course, including QA troubleshooting notes and Python guides with runnable examples.

| Date | Note |
|:-----|:-----|
| 2026-10-25 | [Jira ticket to review-ready test plan PDF](learnings/2026-10-25-jira-ticket-to-test-plan-pdf.md) |
| 2026-11-01 | [Salesforce login Selenium framework from a RICE-POT prompt](learnings/2026-11-01-salesforce-login-selenium-from-rice-pot.md) |
| 2026-11-15 | [Jira 401 from a malformed API token in .env](learnings/2026-11-15-jira-401-malformed-token.md) |
| 2026-11-15 | [Moving a settings-page app to a public serverless host](learnings/2026-11-15-serverless-per-request-credentials.md) |
| 2026-12-12 | [Python `pass` vs `continue`](learnings/2026-12-12-python-pass-vs-continue.md) |
| 2026-12-12 | [Using `break` in Python](learnings/2026-12-12-python-break.md) |
| 2026-12-13 | [Python list cheat sheet](learnings/2026-12-13-python-list-cheat-sheet.md) |
| 2026-12-19 | [Global vs instance vs local variables in Python](learnings/2026-12-19-python-global-vs-instance-vs-local-variables.md) |
| 2026-12-20 | [Class, static, instance and global variables in Python](learnings/2026-12-20-python-class-static-instance-global-variables.md) |
