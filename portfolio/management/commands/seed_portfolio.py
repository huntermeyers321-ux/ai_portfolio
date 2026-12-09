"""Loads the portfolio content. Safe to re-run: it updates rows by slug/name instead of duplicating.
Render's free tier wipes the SQLite file on every deploy, so start.sh runs this on boot."""
from django.core.management.base import BaseCommand
from portfolio.models import Project, Skill, Experience

PROJECTS = [
    dict(
        slug="chatbot", order=1, category="ai", completed="2026-08-30",
        title="Hunter's AI Advisor (Chatbase chatbot)",
        summary="A knowledge-grounded chatbot that answers small-business owners' questions about adopting AI, built and deployed on Chatbase.",
        business_problem=(
            "Small-business owners are curious about AI but do not know where to start, and an AI consultant cannot be online to answer "
            "the same first questions all day. The chatbot sits on the consultant's website and handles the basics: How can AI help my "
            "business? What are the risks? When does an AI agent make sense? It answers only from vetted sources so it never gives a client "
            "made-up advice."
        ),
        tools_used="Chatbase, custom instructions (role + constraints), NIST AI Risk Management Framework, Anthropic 'Building Effective Agents', Stanford AI Index",
        key_features=(
            "Three curated knowledge sources uploaded as the bot's only training material\n"
            "Role instructions: professional tone, simplified answers, answer only from the sources\n"
            "Guardrails: admits when it does not know instead of inventing an answer, stays on topic\n"
            "Deployed as a public Chatbase chat page, embeddable as a website widget\n"
            "Tested three ways: an answerable question, a question that needs the instructions, and an unanswerable question"
        ),
        role="Individual project. I chose the use case and audience, picked and uploaded the sources, wrote the role and constraint instructions, ran the three tests, and wrote the write-up.",
        challenge=(
            "Getting the bot to refuse cleanly. Early versions would pad an answer when the sources did not cover the question. The fix was "
            "tightening the instructions to rely exclusively on the uploaded sources and to say plainly when information is not available."
        ),
        lessons_learned=(
            "A chatbot is only as trustworthy as its sources and its guardrails. The role prompt sets personality and format; the constraints "
            "are what stop hallucination. Testing the failure case (a question it cannot answer) matters more than testing the easy case."
        ),
        image="portfolio/img/chatbot-instructions.png", image_caption="The role and constraint instructions that govern Hunter's AI Advisor.",
        demo_url="https://www.chatbase.co/Of51syPvtyy1x1OIWDy0E/help", demo_label="Try the chatbot",
    ),
    dict(
        slug="n8n-handyman-agents", order=2, category="ai", completed="2026-10-19",
        title="n8n Multi-Agent Handyman Workflow",
        summary="A no-code n8n workflow where four AI agents turn a Google Form service request into a priced, scheduled, emailed quote.",
        business_problem=(
            "A handyman company gets requests through a web form in the customer's own words. Someone has to read each one, figure out which "
            "service it is, look up the price, add travel and urgency fees, propose appointment times, and write back. The workflow automates that "
            "whole path while keeping prices in a spreadsheet the owner can edit without touching the automation."
        ),
        tools_used="n8n (self-hosted in Docker), OpenAI gpt-4o-mini, Google Forms, Google Sheets, Gmail, Google Cloud OAuth, JavaScript Code nodes, Adzuna API (job-search lab)",
        key_features=(
            "Google Sheets trigger fires when a new form response lands in the Customer_Requests tab\n"
            "Intake Agent reads the free-text description and maps it to a catalog service without a dropdown\n"
            "Pricing Agent looks up base price, travel fee by ZIP, and urgency fee from three sheet tabs, with the total computed in code, not by the LLM\n"
            "Scheduling Agent proposes three appointment slots inside the urgency window and flags conflicts\n"
            "Communications Agent writes the customer email and Gmail sends it\n"
            "Changing a price in the sheet changes the next quote with zero workflow edits (verified with a $120 to $150 test)\n"
            "Warm-up lab: a chat-triggered Job Search Agent that calls the Adzuna API as a tool and logs results to Google Sheets with no duplicate rows"
        ),
        role="Individual project (the course mid-term). I built the form, the four-tab spreadsheet, the trigger, all four agents and their system prompts, the Code node for arithmetic, and the Gmail step, then recorded a full walkthrough of the three test scenarios and the price-change test.",
        challenge=(
            "Keeping data intact across agents. Each agent produced its own structured output, and the Pricing Agent had to get spreadsheet values "
            "instead of guessing. Using Google Sheets as an agent tool and moving the final total into a Code node made the quotes reliable."
        ),
        lessons_learned=(
            "An agent is reasoning plus tools plus memory plus a feedback loop, and the work is in the handoffs. Separate agents with one job each "
            "are easier to debug than one giant prompt, and anything that must be exactly right (math, prices) belongs in code or data, not in the model."
        ),
        image="", image_caption="",
        demo_url="", demo_label="",
    ),
    dict(
        slug="langchain-agent", order=3, category="ai", completed="2026-10-29",
        title="LangChain Agent in Python",
        summary="A Python LangChain agent that chats with memory and searches live job listings through the Adzuna API, logging results to Google Sheets.",
        business_problem=(
            "The n8n unit showed what an agent can do with no code. This project rebuilt the same idea in Python with LangChain so the logic is "
            "portable, version-controlled, and not tied to a visual tool. The use case: a student tells the agent their major and city, and it "
            "finds matching openings and writes them to a spreadsheet."
        ),
        tools_used="Python 3.13, LangChain 1.4, langchain-openai (gpt-4.1-mini), python-dotenv, Adzuna REST API, Google Sheets API via OAuth, VS Code, Git",
        key_features=(
            "check_models.py smoke test that lists available OpenAI models to prove the key and environment work\n"
            "simple.py: one-shot question and answer through a LangChain agent\n"
            "simple2.py: terminal chat loop that keeps conversation history so follow-up questions have context\n"
            "Job-search agent: a tool that queries Adzuna by keywords and location and an agent that decides when to call it\n"
            "Results appended to the same Google Sheet used in the n8n lab\n"
            "API keys kept in a .env file that is git-ignored"
        ),
        role="Individual project built along with the class walkthrough. I set up the virtual environment and requirements, wrote the chat scripts, wired the Adzuna tool, and used AI coding assistants to generate and debug the job-search version.",
        challenge=(
            "Environment problems, not AI problems: a misnamed environment variable, quotes in the .env file, the wrong Python interpreter in VS Code, "
            "and library versions that only run on Python 3.13 or earlier. Reading the traceback carefully fixed each one."
        ),
        lessons_learned=(
            "LangChain's create_agent pattern (model, tools, system prompt) is the same shape as the n8n AI Agent node, which made the concepts "
            "transfer. Setting temperature to 0 matters when the output feeds a tool. Most 'AI bugs' are setup bugs."
        ),
        image="", image_caption="",
        github_url="https://github.com/huntermeyers321-ux/langchain_agent", demo_url="", demo_label="",
    ),
    dict(
        slug="ai-movie-trailer", order=4, category="media", completed="2026-10-01",
        title="The $100 Million Movie Challenge (AI image and video)",
        summary="A team-produced movie concept, three AI-generated posters, and a 30-second AI trailer starring our own team as the characters.",
        business_problem=(
            "Our team was a movie studio pitching the class, as investors, for $100 million. The deliverables were a marketing campaign: three "
            "posters (hero, world, mystery) and a trailer with story, dialogue, sound, and a consistent visual style, all generated with AI from "
            "reference photos of ourselves. The grade came from creativity, prompt engineering, and character consistency across every asset."
        ),
        tools_used="Google AI Studio / Gemini (images), image-to-video generation, CapCut, ChatGPT for prompt refinement, iPhone reference photos",
        key_features=(
            "Original title, genre, premise, cast, setting, and target audience\n"
            "Three posters that share one visual identity but do different marketing jobs\n"
            "30-second trailer: establishing shots, close-ups, an action beat, title card, and tagline\n"
            "Team photos used as reference images so each character still looks like the real person\n"
            "Two documented prompt-evolution examples: original prompt, what was wrong, revised prompt, improved result\n"
            "Live pitch to the class, followed by the investment vote"
        ),
        role="Team project. [TODO: Hunter's part: which posters/scenes/prompts he produced, and who was on the team]",
        challenge=(
            "Character consistency. Image models kept changing faces, ages, and clothing between shots, and some prompts were refused as unsafe. "
            "Shorter prompts, explicit reference images, and describing the character the same way every time fixed most of it."
        ),
        lessons_learned=(
            "Prompting is iteration, not one perfect sentence. Using a chat model to write and refine the generation prompt worked better than "
            "writing it by hand, and curating (rejecting and regenerating) was most of the work."
        ),
        image="", image_caption="",
        demo_url="", demo_label="Watch the trailer",
    ),
    dict(
        slug="machine-learning", order=5, category="ml", completed="2026-11-12",
        title="Machine Learning with scikit-learn",
        summary="Supervised learning in Python: a k-NN classifier that reads handwritten digits at 97.8% accuracy and a regression model that predicts California home values.",
        business_problem=(
            "Businesses lean on two prediction patterns over and over: predict a category (is this transaction fraud, which rating does this "
            "product get, which digit did the customer write on the form) and predict a number (what is this house worth, what will demand be). "
            "This project built both kinds of model on real datasets, measured how well they generalize to data they had never seen, and read the "
            "results the way a decision-maker would: where is the model wrong, and does that matter?"
        ),
        tools_used="Python, scikit-learn, pandas, seaborn, matplotlib, k-Nearest Neighbors, Linear Regression, train_test_split, confusion matrix, VS Code, Git",
        key_features=(
            "Digits classifier: 1,797 handwritten digits (8x8 pixel grids, 64 features) split 75/25, k-NN fit and predict, 97.78% accuracy on the test set\n"
            "Confusion-matrix heatmap showing which digits get confused (8 is the hardest class because people do not close the loops)\n"
            "Iris classifier: same pipeline on a second dataset, printing species names, 97.4% accuracy\n"
            "California housing regression: 20,640 census block groups, 8 features, multiple linear regression with per-feature coefficients (median income matters most)\n"
            "Evaluation beyond the class: MAE, RMSE and R-squared, plus an expected-vs-predicted plot against the perfect-prediction line\n"
            "Diabetes-progression regression as a second exercise\n"
            "All plots saved to files so results are reproducible with one command"
        ),
        role="Individual. Built along with the Nov 3-12 in-class walkthroughs, then rebuilt it as a clean repo with the plots saved to disk and regression metrics added.",
        challenge=(
            "Interpreting results honestly. The housing model's R-squared is about 0.60 and it under-predicts expensive homes, because the data "
            "has no square footage, school quality or distance to the coast. The lesson was that a model is only as good as its features, and "
            "that a number like 97.8% means something different for a ZIP-code reader than it would for a self-driving car."
        ),
        lessons_learned=(
            "fit() is where learning happens and predict() must never see the answers, otherwise the score is meaningless. The confusion matrix tells "
            "you more than accuracy does. And the same five-line pipeline (load, split, fit, predict, score) works for any dataset, which is why "
            "scikit-learn is the starting point for business ML."
        ),
        image="portfolio/img/digits_confusion.png", image_caption="Confusion matrix for the digits k-NN classifier: rows are the true digit, columns the prediction. Off-diagonal cells are the mistakes.",
        github_url="https://github.com/huntermeyers321-ux/ml_scikit_learn", demo_url="", demo_label="",
    ),
    dict(
        slug="court-call", order=6, category="web", completed="2026-12-03",
        title="Court Call: Pickleball League Manager (Django)",
        summary="A Django web app, vibe-coded for a real client, that runs pickleball leagues: players, teams, round-robin schedules, live scores, and standings.",
        business_problem=(
            "Rachel Carter, Director of Pickleball at the Waco Regional Tennis Center, manages leagues with spreadsheets and group texts. Court Call "
            "gives her an admin dashboard to create leagues and sessions, auto-generate round-robin matchups packed onto available courts, and lets "
            "players enter scores from their phones with a join code while spectators follow standings read-only."
        ),
        tools_used="Django 4.2, Python 3.11, SQLite, Bootstrap 5, WhiteNoise, Gunicorn, Render, GitHub, Claude Code (vibe coding)",
        key_features=(
            "League / Player / Team / Session / Match data model with Django admin\n"
            "Round-robin scheduler with court packing and a scramble-pairing mode\n"
            "Join codes for players and spectator codes for read-only viewing (no confusable characters)\n"
            "Score entry that updates W-L, total points, and point differential standings instantly\n"
            "Staff login for the director, seed command for demo data, 15 automated tests\n"
            "Deployed on Render with auto-redeploy from GitHub"
        ),
        role="Individual build from a live client meeting. I captured the requirements, directed the AI-assisted build prompt by prompt, tested every flow, and deployed it.",
        challenge=(
            "Turning a conversational client meeting into a precise spec, and keeping the vibe-coded codebase simple enough that I can explain every "
            "model and view. Render's free tier also resets the database on each deploy, so the app rebuilds its admin user and demo leagues on startup."
        ),
        lessons_learned=(
            "Vibe coding works when you own the requirements and the testing. Knowing Django's structure from the Learning Log project is what made "
            "it possible to steer the AI instead of just accepting whatever it produced."
        ),
        image="", image_caption="",
        github_url="https://github.com/huntermeyers321-ux/court_call", demo_url="https://court-call.onrender.com", demo_label="Live site",
    ),
    dict(
        slug="learning-log", order=7, category="web", required=False, completed="2026-11-17",
        title="Learning Log (Django)",
        summary="My first full Django app: users register, log in, and keep private journals of what they are learning, deployed on Render.",
        business_problem=(
            "Built to learn Django end to end before vibe-coding anything: project and app structure, models and migrations, function views, "
            "templates with inheritance, forms, per-user data ownership, and production deployment."
        ),
        tools_used="Django 4.0, Python 3.11, SQLite, Bootstrap, Gunicorn, Render, GitHub",
        key_features=(
            "Topic and Entry models with owner foreign keys\n"
            "Registration, login, logout with Django's auth system\n"
            "Create and edit forms with CSRF protection\n"
            "Every page checks that the logged-in user owns the data they request\n"
            "Deployed to Render with static files served by Django"
        ),
        role="Individual. Followed the course video series, then fixed the parts that broke on a Linux server (case-sensitive template paths, allowed hosts, HTTPS proxy settings).",
        challenge="The app worked locally and failed on Render. Linux is case-sensitive, so a lowercase templates folder that worked on Windows did not resolve in production.",
        lessons_learned="How a request flows through URLs, views, models, and templates, and why deployment settings (ALLOWED_HOSTS, CSRF_TRUSTED_ORIGINS, static files) are part of the app, not an afterthought.",
        image="", image_caption="",
        github_url="https://github.com/huntermeyers321-ux/learning_log", demo_url="https://learning-log-6pvi.onrender.com/", demo_label="Live site",
    ),
]

SKILLS = [
    ("ai", "Prompt engineering (CO-STAR, role + constraints)", 5, ""),
    ("ai", "Chatbase knowledge-grounded chatbots", 4, ""),
    ("ai", "n8n agent workflows", 4, "multi-agent, Sheets, Gmail"),
    ("ai", "LangChain agents (Python)", 3, ""),
    ("ai", "AI image & video generation", 3, "Gemini, CapCut"),
    ("ai", "AI-assisted coding (Claude Code, Copilot)", 4, ""),
    ("code", "Python", 4, ""),
    ("code", "Django", 4, "3 apps on Render"),
    ("code", "HTML, Bootstrap", 3, ""),
    ("code", "Git & GitHub", 3, ""),
    ("code", "SQL / SQLite", 3, ""),
    ("data", "scikit-learn (regression, classification)", 3, ""),
    ("data", "pandas & data exploration", 3, ""),
    ("data", "Model evaluation (train/test split, metrics)", 3, ""),
    ("biz", "Outbound sales & Salesforce CRM", 5, "branch-leading rep"),
    ("biz", "Project management", 4, "PMO internship"),
    ("biz", "QA testing & defect documentation", 3, ""),
    ("biz", "Presenting & client communication", 4, ""),
]

EXPERIENCE = [
    dict(kind="edu", order=1, title="Bachelor of Business Administration, GPA 3.64", organization="Baylor University", location="Waco, TX", start="Expected May 2027", end="",
         bullets="Majors: Management Information Systems and Management\nEmphases: Project Management and Consulting\nBaylor Distinction Award"),
    dict(kind="work", order=1, title="Quality Assurance Analyst Intern", organization="Texas Farm Bureau Insurance Companies", location="Waco, TX", start="May 2026", end="Jul 2026",
         bullets="Developed and executed test cases and documented software defects for enterprise insurance systems at company headquarters.\nWorked across the Project Management Office, underwriting, and software development teams throughout the QA cycle."),
    dict(kind="work", order=2, title="Inside Sales Representative", organization="ALTIUS Vision", location="San Diego, CA (Remote)", start="Aug 2024", end="Feb 2025",
         bullets="Sold performance prescription contact lenses to patients and eye-care practices in a high-volume, fully remote inside sales role.\nRan a full outbound motion in Salesforce: 20-50 calls a day, daily email follow-up, lead generation, and pipeline tracking.\nBeat the weekly closed-deal target every week, by roughly 50% on average, and finished as the branch's top-selling representative."),
    dict(kind="work", order=3, title="Customer Service Representative", organization="Baskin-Robbins", location="Palos Verdes, CA", start="Dec 2021", end="Aug 2024",
         bullets="Processed 150+ daily transactions on point-of-sale systems with full cash-drawer accuracy during peak hours.\nGrew average ticket size by upselling premium items and focusing on guest experience."),
    dict(kind="lead", order=1, title="Social Chair", organization="Delta Tau Delta", location="Waco, TX", start="Oct 2024", end="Nov 2025",
         bullets="Organized large-scale social events each semester, managing venue logistics and guest coordination for 500+ attendees.\nDirected an $8,000 social budget and negotiated contracts with local vendors; co-hosted campus events with university staff and other Greek organizations."),
]


class Command(BaseCommand):
    help = "Load or refresh portfolio projects, skills, and experience."

    def handle(self, *args, **options):
        for p in PROJECTS:
            data = dict(p)
            slug = data.pop("slug")
            Project.objects.update_or_create(slug=slug, defaults=data)
        for i, (group, name, level, note) in enumerate(SKILLS):
            Skill.objects.update_or_create(name=name, defaults=dict(group=group, level=level, note=note, order=i))
        for e in EXPERIENCE:
            data = dict(e)
            Experience.objects.update_or_create(title=data["title"], organization=data["organization"], defaults=data)
        self.stdout.write(f"Seeded {Project.objects.count()} projects, {Skill.objects.count()} skills, {Experience.objects.count()} experience rows.")
