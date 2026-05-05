"""
RPA Governance Assessment Tool
================================
Assignment No. 07 - RPA
Author: Omais Siddiqui

A command-line tool that evaluates an organization's RPA governance maturity
across 5 key categories using a structured 20-question assessment. It then
produces a detailed maturity report with actionable recommendations.
"""


# ─────────────────────────────────────────────────────────────────
# DATA: All 5 categories, 4 questions each, 5 options scored 1–5
# ─────────────────────────────────────────────────────────────────
CATEGORIES = {
    "Governance Structure": {
        "description": "How well-defined and enforced is RPA leadership and accountability?",
        "questions": [
            {
                "text": "Does your organization have a dedicated RPA Center of Excellence (CoE)?",
                "options": [
                    "No governance structure exists at all.",
                    "Someone informally oversees RPA but with no official mandate.",
                    "An RPA lead exists but no formal CoE is established.",
                    "A CoE exists with defined roles but limited authority.",
                    "A fully operational CoE drives strategy, standards, and oversight."
                ]
            },
            {
                "text": "How clearly are RPA ownership and accountability defined across departments?",
                "options": [
                    "No ownership is defined — bots run without assigned owners.",
                    "Ownership exists informally but is not documented.",
                    "Bot ownership is documented but rarely enforced.",
                    "Ownership is formally assigned and mostly enforced.",
                    "Clear RACI matrix with ownership enforced across all bot layers."
                ]
            },
            {
                "text": "Does your organization have a formal RPA strategy aligned with business goals?",
                "options": [
                    "No RPA strategy exists — automation is ad hoc.",
                    "Some automation goals are stated verbally but not documented.",
                    "A basic RPA roadmap exists but lacks alignment with enterprise goals.",
                    "RPA strategy is documented and reviewed annually.",
                    "RPA strategy is fully integrated into enterprise digital transformation plans."
                ]
            },
            {
                "text": "How does your organization prioritize and approve new RPA initiatives?",
                "options": [
                    "No approval process — anyone can automate anything.",
                    "Approvals happen informally through verbal agreements.",
                    "A basic checklist exists but is not consistently followed.",
                    "Formal intake and scoring criteria used for prioritization.",
                    "Automated intake pipeline with ROI scoring, risk rating, and governance board sign-off."
                ]
            }
        ]
    },
    "Security & Compliance": {
        "description": "How securely are bots designed, deployed, and monitored?",
        "questions": [
            {
                "text": "How are credentials and sensitive data managed for RPA bots?",
                "options": [
                    "Credentials are hardcoded directly in bot scripts.",
                    "Credentials stored in shared spreadsheets or documents.",
                    "Basic credential vaults used but not consistently.",
                    "Centralized vault (e.g., CyberArk) used for most bots.",
                    "Enterprise-grade vault integrated with zero-trust policy and rotation schedules."
                ]
            },
            {
                "text": "How does your RPA program handle audit trails and logging?",
                "options": [
                    "No logging exists — bot actions are untracked.",
                    "Logs exist but are not reviewed or stored systematically.",
                    "Logs are maintained but reviewed only when problems occur.",
                    "Centralized logging with periodic compliance audits.",
                    "Real-time audit trails integrated with SIEM tools and compliance reporting."
                ]
            },
            {
                "text": "How does your organization manage role-based access control (RBAC) for RPA bots?",
                "options": [
                    "Bots run with admin or unrestricted accounts.",
                    "Some access restrictions exist but are inconsistently applied.",
                    "Basic least-privilege model applied to most bots.",
                    "RBAC is formally defined, documented, and reviewed quarterly.",
                    "Dynamic RBAC with automated access reviews and zero-trust enforcement."
                ]
            },
            {
                "text": "How prepared is your organization for RPA-related regulatory compliance (e.g., GDPR, HIPAA, SOX)?",
                "options": [
                    "No awareness of regulatory requirements for RPA.",
                    "Compliance considered informally but not embedded in bot design.",
                    "Some compliance controls exist but coverage is incomplete.",
                    "Compliance requirements mapped to RPA processes with documented controls.",
                    "Continuous compliance monitoring with automated policy enforcement and audit readiness."
                ]
            }
        ]
    },
    "Bot Lifecycle Management": {
        "description": "How well are bots built, tested, maintained, and retired?",
        "questions": [
            {
                "text": "What development standards exist for building RPA bots?",
                "options": [
                    "No standards — each developer builds differently.",
                    "Informal conventions exist but are not enforced.",
                    "Basic coding standards documented but inconsistently followed.",
                    "Formal standards enforced via code reviews.",
                    "Automated standards enforcement with linting, templates, and peer review gates."
                ]
            },
            {
                "text": "How is testing performed before RPA bots go into production?",
                "options": [
                    "No testing — bots are deployed directly to production.",
                    "Developers perform basic manual testing informally.",
                    "Structured UAT is performed but not in a dedicated test environment.",
                    "Formal test plans with UAT, regression, and environment separation.",
                    "Full CI/CD pipeline with automated unit, regression, and performance tests."
                ]
            },
            {
                "text": "How does your organization handle bot failures and exceptions at runtime?",
                "options": [
                    "Bots fail silently — no one is notified.",
                    "Failures are noticed only when business users complain.",
                    "Basic alerting exists but resolution is manual and slow.",
                    "Automated alerts with defined SLAs and response playbooks.",
                    "Proactive self-healing bots with ML-based anomaly detection and auto-recovery."
                ]
            },
            {
                "text": "Does your organization have a formal process for retiring or decommissioning bots?",
                "options": [
                    "Bots are never retired — old bots just stop being used.",
                    "Decommissioning happens informally when someone remembers.",
                    "A basic retirement checklist exists but is rarely followed.",
                    "Formal decommission process with stakeholder sign-off and documentation.",
                    "Automated lifecycle tracking with scheduled reviews and governance-triggered retirement."
                ]
            }
        ]
    },
    "Change Management": {
        "description": "How effectively does the organization manage change around RPA?",
        "questions": [
            {
                "text": "How does your organization communicate RPA changes to affected employees?",
                "options": [
                    "No communication — employees discover changes on their own.",
                    "Ad hoc emails sent when major changes happen.",
                    "Structured announcements exist but are inconsistent.",
                    "Formal change communication plan with stakeholder notifications.",
                    "Multi-channel change communication with feedback loops and impact assessments."
                ]
            },
            {
                "text": "What training and upskilling support exists for employees impacted by RPA?",
                "options": [
                    "No training provided — employees figure it out themselves.",
                    "One-off training sessions organized informally.",
                    "Basic onboarding materials available but not updated regularly.",
                    "Structured training programs aligned with bot deployment timelines.",
                    "Continuous learning ecosystem with role-based paths, certification, and feedback."
                ]
            },
            {
                "text": "How does your organization manage resistance to RPA adoption among staff?",
                "options": [
                    "Resistance is ignored or dismissed.",
                    "Management addresses concerns reactively when escalated.",
                    "Basic change champions exist but are not empowered.",
                    "Formal change management plan with stakeholder engagement strategy.",
                    "Proactive resistance management with engagement metrics, champions network, and executive sponsorship."
                ]
            },
            {
                "text": "How are business process changes (upstream/downstream) tracked and communicated to RPA teams?",
                "options": [
                    "Process changes are not communicated — bots break unexpectedly.",
                    "Changes communicated informally with no formal notification.",
                    "Basic dependency mapping exists but is not kept updated.",
                    "Change impact assessments performed before major process changes.",
                    "Automated dependency tracking with real-time notifications and bot impact analysis."
                ]
            }
        ]
    },
    "Future Readiness": {
        "description": "How prepared is the organization for the next generation of intelligent automation?",
        "questions": [
            {
                "text": "How is your organization exploring AI/ML integration with RPA (Intelligent Automation)?",
                "options": [
                    "No awareness or interest in AI-powered automation.",
                    "AI discussed conceptually but no pilots or plans exist.",
                    "1-2 proof-of-concept projects underway with AI/RPA integration.",
                    "AI augmentation (OCR, NLP, ML) integrated in several active bots.",
                    "Full intelligent automation strategy with AI orchestration, continuous learning pipelines."
                ]
            },
            {
                "text": "Does your organization measure the ROI and business impact of RPA bots?",
                "options": [
                    "No ROI tracking — benefits are assumed but not measured.",
                    "Basic time savings tracked informally by individual teams.",
                    "ROI calculated post-deployment but not tied to business KPIs.",
                    "Formal ROI framework with predefined KPIs tracked per bot.",
                    "Real-time value dashboards with automated benefit realization tracking and exec reporting."
                ]
            },
            {
                "text": "How scalable is your current RPA infrastructure for future growth?",
                "options": [
                    "Infrastructure not designed for scale — bottlenecks exist today.",
                    "Scalability considered informally but no formal planning.",
                    "Basic scalability planning done but not tested under load.",
                    "Infrastructure reviewed annually for capacity and performance.",
                    "Cloud-native, elastic RPA infrastructure with auto-scaling and load balancing."
                ]
            },
            {
                "text": "How well does your organization foster a culture of continuous automation improvement?",
                "options": [
                    "No culture of improvement — automation is set-and-forget.",
                    "Individual champions drive improvements but without organizational support.",
                    "Annual reviews of automation portfolio happen sporadically.",
                    "Quarterly reviews with defined improvement targets and KPIs.",
                    "Embedded continuous improvement culture with innovation sprints, hackathons, and CoE-led maturity roadmap."
                ]
            }
        ]
    }
}

# ─────────────────────────────────────────────────────────────────
# MATURITY MODEL: Score ranges mapped to maturity level labels
# ─────────────────────────────────────────────────────────────────
def assign_maturity_level(score):
    """
    Returns a maturity label based on the numeric average score.
    Ranges follow the standard 5-level RPA governance maturity model.
    """
    if score <= 1.5:
        return "Initial"
    elif score <= 2.5:
        return "Developing"
    elif score <= 3.5:
        return "Defined"
    elif score <= 4.5:
        return "Managed"
    else:
        return "Optimizing"


# ─────────────────────────────────────────────────────────────────
# INPUT: Ask a single question and validate the answer is 1-5
# ─────────────────────────────────────────────────────────────────
def ask_question(question_num, question_data):
    """
    Displays a question with its 5 labeled options and collects a
    validated integer response between 1 and 5.
    Returns the integer score (1–5).
    """
    print(f"\n  Q{question_num}: {question_data['text']}")
    print()
    for i, option in enumerate(question_data["options"], start=1):
        print(f"    [{i}] {option}")
    print()

    while True:
        try:
            answer = input("  Enter your choice (1–5): ").strip()
            score = int(answer)
            if 1 <= score <= 5:
                return score
            else:
                print("  ⚠  Please enter a number between 1 and 5.")
        except ValueError:
            # Handles non-numeric input gracefully
            print("  ⚠  Invalid input. Please type a number between 1 and 5.")


# ─────────────────────────────────────────────────────────────────
# ASSESSMENT: Loop through all categories and questions
# ─────────────────────────────────────────────────────────────────
def run_assessment():
    """
    Iterates through all 5 categories and 4 questions each (20 total).
    Returns a dict: { category_name: [score1, score2, score3, score4] }
    """
    print("\n" + "=" * 65)
    print("   RPA GOVERNANCE ASSESSMENT TOOL")
    print("   Evaluate Your Automation Maturity — 20 Questions")
    print("=" * 65)
    print("\n  Instructions:")
    print("  • Answer each question by typing a number from 1 to 5.")
    print("  • 1 = Lowest maturity   |   5 = Highest maturity")
    print("  • Be honest — this tool is only as useful as your answers.\n")

    all_scores = {}
    question_counter = 1

    for category_name, category_data in CATEGORIES.items():
        print("\n" + "─" * 65)
        print(f"  CATEGORY: {category_name.upper()}")
        print(f"  {category_data['description']}")
        print("─" * 65)

        category_scores = []
        for question in category_data["questions"]:
            score = ask_question(question_counter, question)
            category_scores.append(score)
            question_counter += 1

        all_scores[category_name] = category_scores

    return all_scores


# ─────────────────────────────────────────────────────────────────
# SCORING: Calculate per-category averages and overall score
# ─────────────────────────────────────────────────────────────────
def calculate_scores(all_scores):
    """
    Takes raw scores dict and returns:
      - category_averages: { category: float average }
      - overall_score: float (mean of all 20 answers)
    """
    category_averages = {}
    total_sum = 0
    total_count = 0

    for category, scores in all_scores.items():
        avg = sum(scores) / len(scores)
        category_averages[category] = round(avg, 2)
        total_sum += sum(scores)
        total_count += len(scores)

    overall_score = round(total_sum / total_count, 2)
    return category_averages, overall_score


# ─────────────────────────────────────────────────────────────────
# RECOMMENDATIONS: Generate targeted advice for lowest 2 categories
# ─────────────────────────────────────────────────────────────────

# Recommendation bank — 3 specific recommendations per category
RECOMMENDATIONS = {
    "Governance Structure": [
        "Establish a formal RPA Center of Excellence (CoE) with clearly defined roles "
        "(CoE Lead, Bot Owner, Business Analyst, Developer) and a governance charter.",
        "Develop an RPA strategy document aligned to your 3-year digital transformation roadmap, "
        "reviewed and updated annually by senior leadership.",
        "Implement a formal intake and prioritization process using an ROI scoring matrix and "
        "risk assessment to approve new automation initiatives."
    ],
    "Security & Compliance": [
        "Migrate all bot credentials to a centralized, enterprise-grade vault (e.g., CyberArk or "
        "HashiCorp Vault) and enforce automatic rotation policies.",
        "Implement centralized logging integrated with your SIEM platform to capture all bot "
        "actions, errors, and data access events for compliance audits.",
        "Conduct a compliance gap analysis mapping your RPA processes to applicable regulations "
        "(GDPR, HIPAA, SOX) and embed controls directly into your bot design standards."
    ],
    "Bot Lifecycle Management": [
        "Create and enforce a standardized Bot Development Framework (BDF) including coding "
        "templates, naming conventions, error-handling patterns, and peer review gates.",
        "Build a dedicated test environment with automated regression testing pipelines so every "
        "bot change is validated before reaching production.",
        "Implement a formal decommission and retirement policy with scheduled lifecycle reviews "
        "every 6 months to identify and safely retire underperforming or obsolete bots."
    ],
    "Change Management": [
        "Develop a structured change communication plan that notifies impacted stakeholders at "
        "least 2 weeks before any bot deployment, update, or retirement.",
        "Launch a role-based RPA training program with separate tracks for end-users, process "
        "owners, and developers — updated with each major platform release.",
        "Build a change champions network across business units to proactively drive adoption, "
        "address resistance, and surface process improvement opportunities."
    ],
    "Future Readiness": [
        "Pilot at least two Intelligent Automation use cases by integrating RPA with AI/ML "
        "capabilities (e.g., OCR, NLP sentiment analysis, or predictive routing).",
        "Deploy a real-time RPA value dashboard tracking FTE savings, error reduction, cycle-time "
        "improvement, and cost avoidance per bot — reported to leadership monthly.",
        "Migrate your RPA infrastructure to a cloud-native, auto-scalable architecture and conduct "
        "annual load-testing to validate capacity for future growth."
    ]
}


def generate_recommendations(category_averages):
    """
    Identifies the 2 lowest-scoring categories and returns
    3 specific, targeted recommendations for each one.
    """
    # Sort categories by score (ascending) to find the weakest areas
    sorted_categories = sorted(category_averages.items(), key=lambda x: x[1])
    lowest_two = [cat for cat, _ in sorted_categories[:2]]

    recs = {}
    for category in lowest_two:
        recs[category] = RECOMMENDATIONS[category]

    return recs


# ─────────────────────────────────────────────────────────────────
# REPORT: Print the final formatted assessment report
# ─────────────────────────────────────────────────────────────────
def print_report(category_averages, overall_score, recommendations):
    """
    Prints the complete formatted assessment report to the terminal,
    including per-category scores, maturity labels, overall score,
    and targeted recommendations for the two weakest areas.
    """
    print("\n\n" + "=" * 65)
    print("   RPA GOVERNANCE MATURITY REPORT")
    print("=" * 65)

    # ── Category Scores ──
    print("\n  CATEGORY SCORES")
    print("  " + "─" * 61)
    print(f"  {'Category':<30} {'Score':>6}  {'Maturity Level'}")
    print("  " + "─" * 61)

    for category, avg in category_averages.items():
        level = assign_maturity_level(avg)
        bar = "█" * int(avg * 2)  # Visual bar (max 10 blocks at score 5)
        print(f"  {category:<30} {avg:>5.2f}   {level:<12}  {bar}")

    # ── Overall Score ──
    print("\n  " + "─" * 61)
    overall_level = assign_maturity_level(overall_score)
    print(f"\n  OVERALL MATURITY SCORE :  {overall_score:.2f} / 5.00")
    print(f"  OVERALL MATURITY LEVEL :  {overall_level.upper()}")
    print()
    print("  Maturity Scale Reference:")
    print("    1.0 – 1.5  →  Initial       (Ad hoc, reactive, uncontrolled)")
    print("    1.6 – 2.5  →  Developing    (Awareness exists, inconsistent practice)")
    print("    2.6 – 3.5  →  Defined       (Documented standards, partial adoption)")
    print("    3.6 – 4.5  →  Managed       (Measured, enforced, proactive)")
    print("    4.6 – 5.0  →  Optimizing    (Continuous improvement, industry-leading)")

    # ── Recommendations ──
    print("\n  " + "=" * 61)
    print("  PRIORITY RECOMMENDATIONS")
    print("  (Based on your 2 lowest-scoring categories)")
    print("  " + "=" * 61)

    for category, recs in recommendations.items():
        score = category_averages[category]
        level = assign_maturity_level(score)
        print(f"\n  ► {category.upper()}  (Score: {score:.2f} — {level})")
        print()
        for i, rec in enumerate(recs, start=1):
            # Word-wrap long recommendations at ~60 chars for clean terminal display
            words = rec.split()
            line = f"    {i}. "
            indent = " " * 7
            for word in words:
                if len(line) + len(word) + 1 > 65:
                    print(line)
                    line = indent + word + " "
                else:
                    line += word + " "
            print(line.rstrip())
            print()

    print("=" * 65)
    print("  Assessment complete. Thank you.")
    print("=" * 65 + "\n")


# ─────────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────────
def main():
    """
    Main controller function. Orchestrates the full assessment flow:
    1. Run interactive assessment (collect 20 answers)
    2. Calculate category and overall scores
    3. Generate targeted recommendations
    4. Print the formatted report
    """
    try:
        # Step 1: Collect answers
        all_scores = run_assessment()

        # Step 2: Compute averages
        category_averages, overall_score = calculate_scores(all_scores)

        # Step 3: Determine recommendations for weakest areas
        recommendations = generate_recommendations(category_averages)

        # Step 4: Display the final report
        print_report(category_averages, overall_score, recommendations)

    except KeyboardInterrupt:
        # Gracefully handle Ctrl+C during the assessment
        print("\n\n  Assessment cancelled. Run the program again to restart.\n")


# Standard Python entry-point guard
if __name__ == "__main__":
    main()
