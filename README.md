# Assignment No. 07 — RPA Governance Assessment Tool

**Course:** Robotic Process Automation  
**Student:** Omais Siddiqui  
**Tool:** Python Command-Line RPA Governance Maturity Assessment

---

## What This Tool Does

This tool simulates a **real-world RPA consulting assessment** used to evaluate governance maturity across five key dimensions. It asks **20 structured multiple-choice questions** and produces a **maturity report** with scores, maturity levels, and targeted recommendations.

---

## Requirements

- Python 3.7 or higher (no third-party libraries needed)

---

## How to Run

### Option 1 — From Terminal

```bash
cd "/Users/omaissaeedsiddiqui/Desktop/Assignment No 07 RPA"
python3 rpa_governance_tool.py
```

### Option 2 — From Any Directory

```bash
python3 "/Users/omaissaeedsiddiqui/Desktop/Assignment No 07 RPA/rpa_governance_tool.py"
```

---

## Assessment Structure

| Category | Questions | Focus Area |
|---|---|---|
| Governance Structure | 4 | CoE, ownership, strategy, intake |
| Security & Compliance | 4 | Credentials, audit, RBAC, regulations |
| Bot Lifecycle Management | 4 | Standards, testing, exceptions, retirement |
| Change Management | 4 | Communication, training, resistance, process change |
| Future Readiness | 4 | AI/ML, ROI tracking, scalability, culture |

**Total: 20 questions | Score per answer: 1–5**

---

## Maturity Levels

| Score Range | Level | Description |
|---|---|---|
| 1.0 – 1.5 | **Initial** | Ad hoc, reactive, uncontrolled |
| 1.6 – 2.5 | **Developing** | Awareness exists, inconsistent practice |
| 2.6 – 3.5 | **Defined** | Documented standards, partial adoption |
| 3.6 – 4.5 | **Managed** | Measured, enforced, proactive |
| 4.6 – 5.0 | **Optimizing** | Continuous improvement, industry-leading |

---

## Example Output 1 — Low Maturity Organization

> All answers scored **1** (Initial stage)

```
==================================================================
   RPA GOVERNANCE MATURITY REPORT
==================================================================

  CATEGORY SCORES
  ─────────────────────────────────────────────────────────────
  Category                        Score  Maturity Level
  ─────────────────────────────────────────────────────────────
  Governance Structure             1.00   Initial       ██
  Security & Compliance            1.00   Initial       ██
  Bot Lifecycle Management         1.00   Initial       ██
  Change Management                1.00   Initial       ██
  Future Readiness                 1.00   Initial       ██

  ─────────────────────────────────────────────────────────────

  OVERALL MATURITY SCORE :  1.00 / 5.00
  OVERALL MATURITY LEVEL :  INITIAL

  ================================================================
  PRIORITY RECOMMENDATIONS
  (Based on your 2 lowest-scoring categories)
  ================================================================

  ► GOVERNANCE STRUCTURE  (Score: 1.00 — Initial)

    1. Establish a formal RPA Center of Excellence (CoE) with
       clearly defined roles (CoE Lead, Bot Owner, Business
       Analyst, Developer) and a governance charter.

    2. Develop an RPA strategy document aligned to your 3-year
       digital transformation roadmap, reviewed and updated
       annually by senior leadership.

    3. Implement a formal intake and prioritization process using
       an ROI scoring matrix and risk assessment to approve new
       automation initiatives.

  ► SECURITY & COMPLIANCE  (Score: 1.00 — Initial)

    1. Migrate all bot credentials to a centralized,
       enterprise-grade vault (e.g., CyberArk or HashiCorp
       Vault) and enforce automatic rotation policies.

    2. Implement centralized logging integrated with your SIEM
       platform to capture all bot actions, errors, and data
       access events for compliance audits.

    3. Conduct a compliance gap analysis mapping your RPA
       processes to applicable regulations (GDPR, HIPAA, SOX)
       and embed controls directly into your bot design
       standards.

==================================================================
  Assessment complete. Thank you.
==================================================================
```

---

## Example Output 2 — High Maturity Organization

> All answers scored **5** (Optimizing stage)

```
==================================================================
   RPA GOVERNANCE MATURITY REPORT
==================================================================

  CATEGORY SCORES
  ─────────────────────────────────────────────────────────────
  Category                        Score  Maturity Level
  ─────────────────────────────────────────────────────────────
  Governance Structure             5.00   Optimizing    ██████████
  Security & Compliance            5.00   Optimizing    ██████████
  Bot Lifecycle Management         5.00   Optimizing    ██████████
  Change Management                5.00   Optimizing    ██████████
  Future Readiness                 5.00   Optimizing    ██████████

  ─────────────────────────────────────────────────────────────

  OVERALL MATURITY SCORE :  5.00 / 5.00
  OVERALL MATURITY LEVEL :  OPTIMIZING

  ================================================================
  PRIORITY RECOMMENDATIONS
  (Based on your 2 lowest-scoring categories)
  ================================================================

  ► BOT LIFECYCLE MANAGEMENT  (Score: 5.00 — Optimizing)

    1. Maintain your automated CI/CD pipeline and schedule
       quarterly framework reviews to incorporate new RPA
       platform capabilities.

    2. Continue investing in self-healing automation and
       expand anomaly detection coverage to newly onboarded bots.

    3. Explore event-driven retirement triggers tied to ROI
       dashboards to automate bot lifecycle decisions.

==================================================================
  Assessment complete. Thank you.
==================================================================
```

---

## Code Structure

```
rpa_governance_tool.py
├── CATEGORIES          ← All 20 questions with 5 scored options
├── RECOMMENDATIONS     ← Recommendation bank (3 per category)
├── assign_maturity_level()   ← Maps score to label
├── ask_question()            ← Displays question, validates input
├── run_assessment()          ← Loops all 20 questions
├── calculate_scores()        ← Averages per category + overall
├── generate_recommendations() ← Picks lowest 2 categories
├── print_report()            ← Formats and prints full report
└── main()                    ← Orchestrates everything
```

---

## GitHub Repository

[https://github.com/omais-eng/assignment-no-07-rpa](https://github.com/omais-eng/assignment-no-07-rpa)
