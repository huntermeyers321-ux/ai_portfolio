"""Loads the portfolio content. Safe to re-run: it updates rows by slug/name instead of duplicating.
Render's free tier wipes the SQLite file on every deploy, so start.sh runs this on boot."""
from django.core.management.base import BaseCommand
from portfolio.models import Project, Skill, Experience

PROJECTS = [
    dict(
        slug="chatbot", order=8, category="ai", required=False, completed="2026-08-30",
        title="Hunter's AI Assistant (Chatbase chatbot)",
        summary="A knowledge-grounded Chatbase chatbot, first built to advise small-business owners on AI and now retrained as the assistant in the corner of this site that answers questions about me.",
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
            "Tested three ways: an answerable question, a question that needs the instructions, and an unanswerable question\n"
            "December update: retrained on an About Hunter knowledge file and my resume, renamed Hunter's AI Assistant, and embedded on every page of this portfolio (bottom right)"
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
        image="portfolio/img/chatbot-instructions.png", image_caption="The original role and constraint instructions from the August build; the December version uses the same pattern with Hunter as the subject.",
        demo_url="https://www.chatbase.co/Of51syPvtyy1x1OIWDy0E/help", demo_label="Open the chatbot",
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
        image="portfolio/img/n8n-jobsearch-run.jpg", image_caption="The n8n Job Search Agent after a successful run: chat trigger, AI Agent with model, memory, Adzuna tool and output parser, then Code and Google Sheets. The handyman mid-term used the same building blocks with four agents (diagram below).",
        demo_url="", demo_label="",
    ),
    dict(
        slug="langchain-agent", order=3, category="ai", completed="2026-10-29",
        title="LangChain Agent in Python",
        summary="A Python LangChain agent that chats with memory and searches live job listings through the Adzuna API, logging every result to a CSV with no duplicates.",
        business_problem=(
            "The n8n unit showed what an agent can do with no code. This project rebuilt the same idea in Python with LangChain so the logic is "
            "portable, version-controlled, and not tied to a visual tool. The use case: a student tells the agent their major and city, and it "
            "finds matching openings and logs them to a spreadsheet file."
        ),
        tools_used="Python 3.13, LangChain 1.4, langchain-openai (gpt-4.1-mini), python-dotenv, Adzuna REST API, Python csv module, VS Code, Git",
        key_features=(
            "check_models.py smoke test that lists available OpenAI models to prove the key and environment work\n"
            "simple.py: one-shot question and answer through a LangChain agent\n"
            "simple2.py: terminal chat loop that keeps conversation history so follow-up questions have context\n"
            "Job-search agent: a tool that queries Adzuna by keywords and location and an agent that decides when to call it\n"
            "Every listing appended to jobs_log.csv, skipping ids already logged, the same no-duplicates rule as the n8n Sheets log\n"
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
        image="portfolio/img/langchain-agent-flow.png", image_caption="How job_search_agent.py is wired: the agent decides when to call the search_jobs tool, which hits the Adzuna API and logs results without duplicates.",
        github_url="https://github.com/huntermeyers321-ux/langchain_agent", demo_url="", demo_label="",
    ),
    dict(
        slug="baylor-breakout-trailer", order=6, category="media", completed="2026-10-01",
        title="Baylor Breakout: AI Movie Trailer ($100 Million Movie Challenge)",
        summary="A team exercise in AI image and video generation: posters and a 30-second trailer for a campus mystery called Baylor Breakout, and an honest look at where today's generators still fall short.",
        business_problem=(
            "Our team was a movie studio pitching the class, as investors, for $100 million. The deliverables were a full marketing campaign: an "
            "original concept, three posters (hero, world, mystery) and a 30-second trailer with story, dialogue, sound and one consistent visual "
            "style, all generated with AI from reference photos of ourselves. Premise: an evil computer scientist injects the Baylor bear mascot with "
            "a serum that turns it feral, and three students have to stop it. Tagline: Tradition just got teeth."
        ),
        tools_used="CapCut AI (image and video generation, assembly), Google Gemini / AI Studio for images and prompt drafts, ChatGPT for prompt refinement, iPhone reference photos",
        key_features=(
            "Original title, genre (Scooby-Doo style campus mystery, timed for Halloween), premise, cast, setting and target audience\n"
            "Three posters sharing one visual identity: the scientist with the serum, the three heroes, and a mystery poster with Pat Neff Hall and a Baylor-logo serum vial\n"
            "30-second trailer: establishing shots of campus, the villain in the Baylor Computer Science Lab, the feral bear at the gates, the heroes with a campus map, title card and tagline\n"
            "Team members as the characters, generated from our own photos; the professor as the villain\n"
            "Two documented prompt-evolution examples: original prompt, what was wrong, revised prompt, improved result\n"
            "Live pitch to the class followed by the $100 million investment vote"
        ),
        role="Team project. We built the concept together, took reference photos of ourselves, generated the character and scene images and the three posters, and assembled the trailer with music and the title card in CapCut, whose free credits let us finish the whole thing at no cost.",
        challenge=(
            "Character consistency. The generators kept prioritizing one teammate's face and would not register the others, and faces, ages and clothing "
            "drifted between shots. We uploaded many more reference images, described each character the same way every time, and kept clips short, "
            "because quality dropped sharply past five or six seconds."
        ),
        lessons_learned=(
            "This is the project I would redo first, and that is the point of it. Prompting is iteration, not one perfect sentence: using a chat model "
            "to write and refine the generation prompt (theme, style, premise, shot by shot) beat writing it by hand, and most of the real work was "
            "curation, rejecting output and regenerating. I also learned where the tools break: consistent faces, clips longer than a few seconds, and "
            "anything the safety filter misreads. For a business, that means AI media is great for concepts and storyboards today, and still needs a "
            "human editor before it is customer-facing."
        ),
        image="portfolio/img/movie-title.jpg", image_caption="Title card from the Baylor Breakout trailer.",
        demo_url="/static/portfolio/baylor-breakout-trailer.mp4", demo_label="Watch the trailer",
    ),
    dict(
        slug="machine-learning", order=4, category="ml", completed="2026-11-12",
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
        slug="court-call", order=5, category="web", required=True, completed="2026-12-03",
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
        image="portfolio/img/court-call-home.jpg", image_caption="Court Call home page: players enter a join code, spectators browse open leagues, the director signs in as admin.",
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
        image="portfolio/img/learning-log-home.jpg", image_caption="Learning Log home page, live on Render.",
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
