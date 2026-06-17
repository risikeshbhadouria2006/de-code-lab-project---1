"""
╔══════════════════════════════════════════════════════════════════╗
║          COLLEGE SURVIVAL ASSISTANT PRO                          ║
║          Rule-Based AI Chatbot for Engineering Students          ║
║          Version: 1.0  |  Author: First Year Engineering Project ║
╚══════════════════════════════════════════════════════════════════╝

DESCRIPTION:
    A professional rule-based chatbot that helps engineering students
    with academics, coding, placements, internships, productivity,
    AI careers, and student life — using only core Python.

TECH STACK:
    - Python (if-elif-else, while loops, functions, dicts, lists)
    - No ML / No APIs / No Databases
"""

import datetime
import random

# ──────────────────────────────────────────────
# MOTIVATIONAL QUOTES DATABASE
# ──────────────────────────────────────────────
MOTIVATIONAL_QUOTES = [
    "🌟 'The expert in anything was once a beginner.' — Helen Hayes",
    "🔥 'Success is not final, failure is not fatal: it is the courage to continue that counts.' — Churchill",
    "💡 'The only way to do great work is to love what you do.' — Steve Jobs",
    "🚀 'Don't watch the clock; do what it does. Keep going.' — Sam Levenson",
    "⚡ 'It always seems impossible until it's done.' — Nelson Mandela",
    "🎯 'A person who never made a mistake never tried anything new.' — Einstein",
    "💪 'Believe you can and you're halfway there.' — Theodore Roosevelt",
    "📚 'The more that you read, the more things you will know.' — Dr. Seuss",
    "🏆 'Success usually comes to those who are too busy to be looking for it.' — Thoreau",
    "🌱 'The secret of getting ahead is getting started.' — Mark Twain",
]

# ──────────────────────────────────────────────
# DAILY PRODUCTIVITY TIPS
# ──────────────────────────────────────────────
PRODUCTIVITY_TIPS = [
    "📌 Tip: Use the Pomodoro Technique — 25 min work, 5 min break.",
    "📌 Tip: Write your top 3 tasks every morning before checking your phone.",
    "📌 Tip: Review your notes within 24 hours of a lecture to retain 70% more.",
    "📌 Tip: Code for at least 1 hour daily — consistency beats intensity.",
    "📌 Tip: Sleep 7-8 hours. A tired brain learns 40% slower.",
    "📌 Tip: Turn off notifications during study sessions.",
    "📌 Tip: Drink water every 30 minutes while studying.",
    "📌 Tip: Use GitHub daily — employers check your green contribution graph.",
    "📌 Tip: Learn in public — blog, post, or tweet what you study.",
    "📌 Tip: Plan your week every Sunday evening in 10 minutes.",
]

# ──────────────────────────────────────────────
# RESPONSE LIBRARY (Dictionary-based)
# ──────────────────────────────────────────────
RESPONSES = {

    # ── GREETINGS ──────────────────────────────
    "hi": """
👋 Hello! Welcome to **College Survival Assistant Pro**!

I'm your AI-powered college companion — here to guide you through:
  📚  Academics & Exam Strategies
  💻  Coding & DSA Roadmaps
  🚀  Placement & Interview Prep
  🎯  Internship Guidance
  🤖  AI Career Paths
  ⚡  Productivity & Focus
  😌  Stress Management & Motivation

💬 Type any topic or command to get started.
📋 Type **help** to see all available commands.

{quote}
""",

    "hello": """
🎓 Hello, future tech leader!

You've reached **College Survival Assistant Pro** — your smartest study companion.

🔥 Quick Start Commands:
  → study tips          → placement roadmap
  → dsa roadmap         → ai career guidance
  → python roadmap      → internship roadmap
  → productivity tips   → motivation

What would you like to explore today?
{quote}
""",

    "hey": """
Hey there! 👋 Great to see you here.

I'm your **College Survival Assistant** — built to help you crush your engineering journey! 🚀

💡 Today's Quick Pick:
  • {tip}

Ask me anything! Try: "how to improve cgpa" or "placement roadmap"
""",

    "good morning": """
☀️ Good Morning, Champion!

Starting your day right is the #1 secret of top students. Here's your morning power routine:

  ✅ 6:00 AM  — Wake up (no snooze!)
  ✅ 6:10 AM  — Hydrate (drink 2 glasses of water)
  ✅ 6:20 AM  — Light exercise / walk (15-20 min)
  ✅ 6:45 AM  — Review yesterday's notes (15 min)
  ✅ 7:00 AM  — Plan your top 3 goals for today
  ✅ 7:15 AM  — Breakfast (fuel your brain!)
  ✅ 8:00 AM  — Begin your most important task

🔥 Morning Insight: "Win the morning, win the day!"

{quote}
""",

    "good evening": """
🌙 Good Evening!

As the day winds down, here's your evening checklist for a productive close:

  ✅ Review what you studied/accomplished today
  ✅ Update your to-do list for tomorrow
  ✅ Solve 1-2 LeetCode problems (easy/medium)
  ✅ Read something technical for 20 minutes
  ✅ Prepare your bag/laptop for tomorrow
  ✅ Sleep by 10:30 PM (protect your 8 hours!)

🧘 Evening Tip: Avoid screens 30 min before sleep — your brain will thank you.

{quote}
""",

    # ── ACADEMICS ──────────────────────────────
    "study tips": """
📚 ULTIMATE STUDY TIPS FOR ENGINEERING STUDENTS
═══════════════════════════════════════════════

🔬 PROVEN TECHNIQUES:

  1️⃣  ACTIVE RECALL — Don't just re-read. Close the book and write what you remember.
  2️⃣  SPACED REPETITION — Revise after 1 day → 3 days → 7 days → 21 days.
  3️⃣  FEYNMAN TECHNIQUE — Explain concepts in simple English. If you can't, you don't know it.
  4️⃣  POMODORO METHOD — 25 min deep work + 5 min break. 4 cycles = 1 block.
  5️⃣  MIND MAPPING — Draw visual diagrams connecting concepts.

📖 STUDY ENVIRONMENT:
  • Study in the same place daily (builds a habit trigger)
  • Keep your desk clean — cluttered desk = cluttered mind
  • Use blue/white lighting for alertness
  • Background music: lo-fi beats or nature sounds only

📝 NOTE-TAKING:
  • Cornell Notes system: Topic | Notes | Summary
  • Use color coding: Red = Important, Blue = Examples, Green = Formulae
  • Summarize each lecture in under 5 bullet points

⚠️  AVOID:
  • Passive re-reading (most common mistake!)
  • Studying on your bed (you'll sleep!)
  • Multitasking while studying

{tip}
""",

    "exam tips": """
📝 EXAM PREPARATION MASTERY GUIDE
══════════════════════════════════

📅 TIMELINE STRATEGY:
  • 4 weeks before → Complete syllabus revision
  • 2 weeks before → Practice previous year papers
  • 1 week before  → Formulas, definitions, diagrams
  • Night before   → Light revision only. Sleep by 10 PM!
  • Exam morning   → Eat breakfast, arrive 15 min early

✏️ DURING THE EXAM:
  1. Read ALL questions first (2 minutes)
  2. Attempt easy questions first → build confidence
  3. Allocate time per question based on marks
  4. Write neat diagrams with labels — easy marks!
  5. Never leave any question blank — attempt all

📊 SCORING FORMULA:
  Marks = (Concepts × Presentation × Revision) / Stress

🚫 EXAM NIGHT DON'Ts:
  ❌ Don't start new topics the night before
  ❌ Don't skip sleep to study (destroys memory consolidation)
  ❌ Don't miss breakfast on exam day
  ❌ Don't compare with classmates before the exam

💡 Pro Tip: Teach the syllabus to a friend 3 days before the exam.
   If you can teach it, you've mastered it.

{tip}
""",

    "how to improve cgpa": """
🎯 HOW TO IMPROVE YOUR CGPA — COMPLETE GUIDE
══════════════════════════════════════════════

📊 CGPA IMPROVEMENT FRAMEWORK:

  🔵 STEP 1: UNDERSTAND THE GRADING SYSTEM
    • Know exactly how grades map to CGPA in your university
    • Identify which subjects have the highest credit weightage
    • Focus extra effort on high-credit subjects

  🔵 STEP 2: ATTEND ALL CLASSES
    • Presence = Exposure to important topics professors hint at
    • Most professors give 5-10 marks for active participation
    • Attendance of 75%+ is mandatory — don't risk detention

  🔵 STEP 3: CRACK INTERNALS (Internal Assessment)
    • Internals often contribute 40-50% of final marks
    • Submit all assignments — even incomplete ones score points
    • Be present for class tests, quizzes, and seminars

  🔵 STEP 4: STRATEGIC SEMESTER PLANNING
    • Week 1-8:  Study consistently, make notes chapter-wise
    • Week 9-12: Start revision + previous year paper practice
    • Week 13-15: Final revision, formula sheets, mock tests

  🔵 STEP 5: SMART STUDY HABITS
    • Study high-weightage topics first
    • Group study for complex subjects (2-3 people max)
    • Join or form a peer-learning group

🏆 TARGET MILESTONES:
  Current CGPA → Target Actions
  Below 6.0   → Focus on clearing backlogs + internals
  6.0 - 7.0   → Improve exam scores + lab work
  7.0 - 8.0   → Consistency + presentation quality
  8.0 - 9.0   → Topper strategies + extra assignments
  9.0+         → Maintain + research/project work

{tip}
""",

    "viva tips": """
🎤 VIVA VOCE PREPARATION — EXPERT GUIDE
════════════════════════════════════════

🧠 WHAT EXAMINERS LOOK FOR:
  • Conceptual clarity (not memorization)
  • Confidence in explaining
  • Practical understanding
  • Ability to answer "why" not just "what"

📋 VIVA PREPARATION STEPS:

  1️⃣  Read the practical manual thoroughly
  2️⃣  Understand the AIM and THEORY of each experiment
  3️⃣  Know the PROCEDURE step-by-step
  4️⃣  Prepare for "What if" questions
  5️⃣  Revise apparatus, formulae, and units
  6️⃣  Practice explaining in 2-minute answers

🗣️  DURING THE VIVA:
  ✅ Maintain eye contact with the examiner
  ✅ Speak slowly and clearly
  ✅ If you don't know — say "I'm not sure but I think..."
  ✅ Ask for clarification if the question is unclear
  ✅ Draw diagrams when explaining — it shows understanding

❓ COMMON VIVA QUESTIONS TO PREPARE:
  • What is the aim of this experiment?
  • What is the principle behind this?
  • What are the sources of error?
  • How would you improve this experiment?
  • What are the real-world applications?

👔 PRESENTATION:
  • Dress neatly and professionally
  • Carry your journal/record book
  • Be polite and respectful

{tip}
""",

    "how to avoid backlogs": """
⚠️  COMPLETE GUIDE TO AVOIDING BACKLOGS
═════════════════════════════════════════

📌 WHAT CAUSES BACKLOGS?
  • Irregular attendance
  • Not studying throughout the semester
  • Leaving everything to the last week
  • Poor exam strategy
  • Underestimating difficult subjects

🛡️  THE ANTI-BACKLOG STRATEGY:

  WEEKLY HABIT (Non-Negotiable):
  ✅ Monday-Friday: Attend ALL lectures
  ✅ Saturday: Weekly revision (2-3 hours)
  ✅ Sunday: Plan next week + solve assignments

  MONTHLY HABIT:
  ✅ Complete all lab practicals on time
  ✅ Submit every assignment (even partial)
  ✅ Identify weak topics and address them early

  BEFORE EXAMS:
  ✅ Practice 3-5 years of previous papers
  ✅ Focus on repeated/high-mark questions
  ✅ Don't leave any unit completely untouched

🚨 BACKLOG RECOVERY PLAN:
  If you already have backlogs:
  1. Don't panic — it's fixable
  2. Register for supplementary exams immediately
  3. Dedicate 4 hours/day to backlog subjects
  4. Focus on important topics (80% marks from 20% syllabus)
  5. Solve previous year papers exhaustively

{tip}
""",

    "best study technique": """
🧠 TOP 5 SCIENTIFICALLY PROVEN STUDY TECHNIQUES
══════════════════════════════════════════════════

1️⃣  ACTIVE RECALL (Most Effective)
   • After reading, close the book and recall key points
   • Effectiveness: ⭐⭐⭐⭐⭐
   • Use flashcards, self-quizzing, blank paper recall

2️⃣  SPACED REPETITION
   • Revisit material at increasing intervals
   • Day 1 → Day 3 → Day 7 → Day 21 → Day 60
   • Beats cramming by 200% for long-term retention
   • Tool: Use Anki app (free)

3️⃣  THE FEYNMAN TECHNIQUE
   • Step 1: Study the concept
   • Step 2: Explain it as if to a 10-year-old
   • Step 3: Identify gaps in your explanation
   • Step 4: Go back, fill gaps, simplify further

4️⃣  INTERLEAVING
   • Don't study one subject for 6 hours
   • Mix subjects: Maths (1hr) → Physics (1hr) → CS (1hr)
   • Builds flexible problem-solving ability

5️⃣  ELABORATIVE INTERROGATION
   • Ask "WHY is this true?" for every fact
   • Connect new knowledge to existing knowledge
   • Creates stronger memory pathways

⚡ BONUS: The 2-Minute Rule
   If a task takes less than 2 minutes — do it NOW.

{tip}
""",

    "semester preparation": """
📅 COMPLETE SEMESTER PREPARATION ROADMAP
══════════════════════════════════════════

🗓️  MONTH-BY-MONTH PLAN:

  MONTH 1 (Beginning):
  ✅ Collect all subject notes/books/materials
  ✅ Create a subject-wise study schedule
  ✅ Attend the first 2 weeks with 100% focus
  ✅ Form or join a study group

  MONTH 2 (Building):
  ✅ Complete Unit 1-2 of each subject
  ✅ Make short notes as you go
  ✅ Start lab practicals seriously
  ✅ Attempt internal assessments well

  MONTH 3 (Mid-Semester):
  ✅ Mid-semester exam preparation
  ✅ Identify weak areas from mid-results
  ✅ Increase study hours to 4-5 hours/day

  MONTH 4-5 (Final Push):
  ✅ Complete full syllabus revision
  ✅ Solve 5+ previous year papers per subject
  ✅ Prepare formula/definition sheets
  ✅ Group revision sessions

  EXAM WEEK:
  ✅ Sleep 8 hours every night
  ✅ Only light revision — no new topics
  ✅ Eat well, stay hydrated

📈 Success Rate with this Plan: Very High!

{tip}
""",

    # ── CODING ──────────────────────────────────
    "what is programming": """
💻 WHAT IS PROGRAMMING? — THE COMPLETE ANSWER
═══════════════════════════════════════════════

📖 DEFINITION:
  Programming is the process of creating instructions that a computer
  can follow to perform specific tasks. These instructions are written
  in a programming language that humans can understand.

🌐 REAL WORLD ANALOGY:
  Think of a computer as a very obedient but very literal servant.
  It does EXACTLY what you tell it — nothing more, nothing less.
  Programming = writing the instructions for this servant.

🛣️  YOUR LEARNING JOURNEY:

  LEVEL 1: BEGINNER
  → Understand what code is
  → Learn variables, data types, loops, conditions
  → Language: Python (easiest to start)
  → Time: 4-6 weeks

  LEVEL 2: INTERMEDIATE
  → Functions, OOP, File I/O
  → Build small projects (calculator, to-do app)
  → Time: 2-3 months

  LEVEL 3: ADVANCED
  → Data Structures & Algorithms
  → System design basics
  → Real-world projects
  → Time: 6-12 months

🏆 Why Learn Programming?
  • Average salary: ₹8-15 LPA for freshers
  • Top companies hire programmers globally
  • Remote work opportunities
  • You can build ANYTHING: apps, websites, AI tools

Start Today with Python: https://python.org

{tip}
""",

    "python roadmap": """
🐍 PYTHON COMPLETE LEARNING ROADMAP
═════════════════════════════════════

📍 PHASE 1: PYTHON BASICS (Month 1-2)
  ✅ Installation & Setup (VS Code + Python)
  ✅ Variables, Data Types (int, float, str, bool)
  ✅ Operators & Expressions
  ✅ Input/Output
  ✅ Conditional Statements (if-elif-else)
  ✅ Loops (for, while)
  ✅ Lists, Tuples, Dictionaries, Sets
  ✅ Functions & Recursion
  ✅ String Manipulation
  ✅ File Handling (read/write files)
  📦 Resource: CS50P, freeCodeCamp YouTube

📍 PHASE 2: INTERMEDIATE PYTHON (Month 3-4)
  ✅ Object-Oriented Programming (OOP)
  ✅ Modules & Packages
  ✅ Exception Handling
  ✅ List Comprehensions
  ✅ Lambda, Map, Filter, Zip
  ✅ Regular Expressions
  ✅ Virtual Environments
  ✅ pip & third-party libraries
  📦 Resource: Automate the Boring Stuff (free book)

📍 PHASE 3: PROJECTS (Month 5-6)
  ✅ Build: To-do CLI App
  ✅ Build: Web Scraper (BeautifulSoup)
  ✅ Build: Data Analyzer (Pandas)
  ✅ Build: REST API (Flask)
  ✅ Build: This Chatbot! 🤖
  📦 Resource: Python.org docs, Real Python

📍 PHASE 4: SPECIALIZATION (Month 7+)
  Choose ONE path:
  🔵 Web Dev   → Django/Flask → Full Stack
  🔵 Data Sci  → Pandas, NumPy, Matplotlib, Scikit-learn
  🔵 AI/ML     → TensorFlow, PyTorch, Hugging Face
  🔵 Automation → Selenium, Playwright, PyAutoGUI

💼 Portfolio: Push every project to GitHub!

{tip}
""",

    "dsa roadmap": """
🔷 DATA STRUCTURES & ALGORITHMS (DSA) ROADMAP
══════════════════════════════════════════════

⏱️  TOTAL TIME: 4-6 months (1-2 hours daily)

📍 PHASE 1: FOUNDATIONS (Week 1-4)
  ✅ Time & Space Complexity (Big O Notation)
  ✅ Arrays & Strings (must master)
  ✅ Two Pointer Technique
  ✅ Sliding Window
  ✅ Prefix Sum

📍 PHASE 2: CORE DATA STRUCTURES (Week 5-12)
  ✅ Linked Lists (Single, Double, Circular)
  ✅ Stacks & Queues
  ✅ Hash Maps & Hash Sets
  ✅ Trees (Binary Tree, BST)
  ✅ Heaps / Priority Queues
  ✅ Graphs (BFS, DFS)
  ✅ Tries

📍 PHASE 3: ALGORITHMS (Week 13-20)
  ✅ Sorting (Merge, Quick, Heap)
  ✅ Binary Search (all patterns)
  ✅ Recursion & Backtracking
  ✅ Dynamic Programming (most important!)
  ✅ Greedy Algorithms
  ✅ Divide & Conquer

📍 PHASE 4: PROBLEM SOLVING (Week 21-24)
  ✅ LeetCode: Solve 150+ problems
  ✅ Focus: Easy (50) → Medium (80) → Hard (20)
  ✅ Company-specific problem sets
  ✅ Mock interviews on Pramp / InterviewBit

🎯 INTERVIEW READINESS CHECKLIST:
  ☐ Arrays ☐ Strings ☐ LinkedList ☐ Trees
  ☐ DP ☐ Graphs ☐ Backtracking ☐ Heaps

Language Choice: Python or Java (fastest to code in interviews)

{tip}
""",

    "coding roadmap": """
💻 ENGINEERING STUDENT CODING ROADMAP
═══════════════════════════════════════

🗺️  YEAR-WISE PLAN:

  📍 YEAR 1 — FOUNDATION
  → Learn C/Python basics
  → Understand computational thinking
  → Build 2-3 small projects
  → Join coding clubs/hackathons

  📍 YEAR 2 — CORE SKILLS
  → Learn DSA (Data Structures & Algorithms)
  → Pick a domain: Web / App / Data / AI
  → Do your first internship (or freelance)
  → Start competitive programming (CodeChef, Codeforces)

  📍 YEAR 3 — SPECIALIZATION
  → Deep dive into your domain
  → Build 3-5 portfolio projects
  → Contribute to Open Source
  → Get a summer internship at a good company

  📍 YEAR 4 — PLACEMENT READY
  → Full DSA revision
  → Mock interviews daily
  → Apply to 50+ companies
  → Negotiate your offer

🧰 ESSENTIAL TOOLS:
  • VS Code (editor)
  • GitHub (version control)
  • LeetCode (DSA practice)
  • LinkedIn (networking)
  • Postman (API testing)

{tip}
""",

    "leetcode tips": """
⚡ LEETCODE MASTERY GUIDE
══════════════════════════

🎯 THE RIGHT APPROACH:

  1️⃣  DON'T GRIND BLINDLY
     • Don't solve 500 random problems
     • Focus on PATTERNS, not problems
     • 150 quality problems > 500 random ones

  2️⃣  TIME LIMIT RULE
     • Give yourself 20-30 min per problem
     • If stuck after 20 min → look at hints
     • After 30 min → look at solution, understand, re-solve

  3️⃣  THE LEARNING LOOP
     Solve → Understand solution → Identify pattern →
     Solve without looking → Revisit after 3 days

  4️⃣  TOPIC-WISE ORDER:
     Arrays → Strings → Hashing → Two Pointers →
     Sliding Window → Binary Search → Linked Lists →
     Trees → Graphs → DP

📊 DAILY TARGETS:
  • Beginner: 1 easy/day
  • Intermediate: 1 medium/day
  • Advanced: 1 medium + attempt 1 hard/day

🏆 MUST-DO LIST:
  → LeetCode Top 150 Interview Questions
  → NeetCode 150 (neetcode.io) — best free resource
  → Company-tagged problems for your target companies

📈 MILESTONE:
  50 problems  → Comfortable with patterns
  150 problems → Ready for most companies
  300 problems → Ready for FAANG-level

{tip}
""",

    "github tips": """
🐙 GITHUB MASTERY FOR ENGINEERING STUDENTS
════════════════════════════════════════════

📌 WHY GITHUB MATTERS:
  • Your GitHub profile IS your portfolio
  • Recruiters check GitHub before calling you
  • Companies like Google, Amazon specifically look for it

🚀 GETTING STARTED:
  ✅ Create account: github.com (use professional username)
  ✅ Set profile picture, bio, and location
  ✅ Add LinkedIn and portfolio website link
  ✅ Pin your 6 best repositories

📂 HOW TO MAINTAIN YOUR GITHUB:
  • Commit code every single day (green squares!)
  • Write clear README.md for every project
  • Use meaningful commit messages
  • Create branches for features

📝 PERFECT README STRUCTURE:
  ## Project Title
  ## Description
  ## Tech Stack
  ## Features
  ## Installation
  ## Screenshots
  ## Author

🌱 OPEN SOURCE CONTRIBUTION:
  • Start with "good first issue" labels
  • Platforms: GitHub, GitLab, Hacktoberfest
  • Even documentation fixes count!

🎯 GITHUB COMMANDS TO KNOW:
  git init         → Initialize a repo
  git add .        → Stage all changes
  git commit -m "" → Commit with message
  git push         → Push to GitHub
  git pull         → Get latest code
  git branch       → List branches
  git merge        → Merge branches

{tip}
""",

    "best coding websites": """
🌐 TOP CODING WEBSITES FOR ENGINEERING STUDENTS
════════════════════════════════════════════════

📚 LEARNING PLATFORMS:
  1. freeCodeCamp.org   — Free, project-based, certified
  2. The Odin Project   — Best for web development
  3. CS50 (Harvard)     — Best CS foundation (free!)
  4. Coursera           — University-grade courses
  5. NPTEL              — IIT/IISc courses (Indian students!)

⚔️  COMPETITIVE PROGRAMMING:
  1. LeetCode           — Best for placements
  2. HackerRank         — Beginner friendly + certifications
  3. CodeChef           — Indian competitive platform
  4. Codeforces         — Advanced competitive programming
  5. InterviewBit       — Interview-focused preparation

🏗️  PROJECT BUILDING:
  1. GitHub             — Version control + showcase
  2. Replit             — Code in browser (no setup)
  3. CodePen            — Frontend projects
  4. Kaggle             — Data science + datasets

📖 DOCUMENTATION & REFERENCE:
  1. MDN Web Docs       — HTML/CSS/JS reference
  2. Python.org         — Official Python docs
  3. GeeksforGeeks      — Concept explanations
  4. Stack Overflow     — Debugging help

🎥 YOUTUBE CHANNELS:
  • Traversy Media, Fireship, CS Dojo, Abdul Bari (DSA)
  • Codevolution, Chai aur Code (Hindi)

{tip}
""",

    # ── INTERNSHIPS ──────────────────────────────
    "internship roadmap": """
🎯 INTERNSHIP ACQUISITION ROADMAP
═══════════════════════════════════

📍 PHASE 1: BUILD (Months 1-4)
  ✅ Learn a marketable skill (Python/Web Dev/Data)
  ✅ Build 2-3 portfolio projects
  ✅ Create GitHub profile (push code daily)
  ✅ Set up LinkedIn professionally

📍 PHASE 2: PREPARE (Months 5-6)
  ✅ Create a 1-page resume (no more than 1 page!)
  ✅ Write a tailored cover letter template
  ✅ Get resume reviewed by seniors/professors
  ✅ Practice behavioral questions (STAR method)

📍 PHASE 3: APPLY (Month 6-7)
  ✅ Apply to 50+ companies (cast a wide net!)
  ✅ Platforms: LinkedIn, Internshala, AngelList, Naukri
  ✅ Ask professors/alumni for referrals
  ✅ Follow up on applications after 1 week

📍 PHASE 4: INTERVIEW (Month 7-8)
  ✅ Technical round: Coding problems (easy-medium)
  ✅ HR round: Why this company? What are your goals?
  ✅ Take notes after every interview (learn from each)

🏆 BEST INTERNSHIP PLATFORMS:
  • Internshala.com   → Largest intern portal in India
  • LinkedIn Jobs     → Best for startups & MNCs
  • AngelList         → Startup internships
  • LetsIntern        → College-friendly
  • Naukri.com        → General job portal
  • Wellfound         → Remote internships

{tip}
""",

    "resume tips": """
📄 RESUME WRITING MASTERCLASS
══════════════════════════════

📏 THE GOLDEN RULE: 1 PAGE ONLY (for freshers)

📋 RESUME STRUCTURE:
  ┌─────────────────────────────────┐
  │  NAME (Large, Bold)             │
  │  Email | Phone | LinkedIn | GitHub │
  ├─────────────────────────────────┤
  │  EDUCATION                      │
  │  College | Degree | CGPA | Year │
  ├─────────────────────────────────┤
  │  SKILLS                         │
  │  Languages, Tools, Frameworks   │
  ├─────────────────────────────────┤
  │  PROJECTS (Most Important!)     │
  │  Name | Tech Stack | Description│
  ├─────────────────────────────────┤
  │  INTERNSHIPS / EXPERIENCE       │
  ├─────────────────────────────────┤
  │  ACHIEVEMENTS / CERTIFICATIONS  │
  └─────────────────────────────────┘

✅ DO:
  • Use action verbs: Built, Designed, Implemented, Led
  • Quantify achievements: "Improved performance by 40%"
  • Include GitHub link prominently
  • Use clean, ATS-friendly format
  • Tailor for each company

❌ DON'T:
  • Use photos, colors, or graphics in resume
  • Write paragraphs — use bullet points
  • Include hobbies unless truly relevant
  • Use fancy fonts or tables (ATS can't read them)
  • Leave gaps unexplained

🔧 TOOLS:
  • Resume.io, Canva (for design)
  • Jobscan.co (ATS checker)
  • Grammarly (spell check)

{tip}
""",

    "linkedin tips": """
💼 LINKEDIN PROFILE OPTIMIZATION GUIDE
════════════════════════════════════════

📊 DID YOU KNOW?
  • 87% of recruiters use LinkedIn to find candidates
  • Profiles with photos get 21x more views
  • "Open to Work" badge gets 2x more recruiter messages

🔑 PROFILE SECTIONS TO PERFECT:

  1. PROFILE PHOTO
     → Professional headshot (not a selfie!)
     → Light background, professional clothes

  2. BANNER/COVER IMAGE
     → Add your skills or a professional quote

  3. HEADLINE (Most Important!)
     ❌ Bad: "Student at XYZ College"
     ✅ Good: "Full Stack Developer | Python | React | Building cool projects"

  4. ABOUT SECTION
     → 3-4 lines about who you are & what you're building
     → Include your goal and contact info

  5. EXPERIENCE & PROJECTS
     → Add every internship, project, and hackathon
     → Describe what you built and impact

  6. SKILLS
     → Add 10-15 skills and get endorsements

  7. EDUCATION
     → Include relevant coursework and achievements

🔗 NETWORKING STRATEGY:
  → Connect with 5 new people daily (seniors, alumni, professionals)
  → Post about what you're learning weekly
  → Comment on industry posts thoughtfully
  → Message professors and professionals (respectfully)

{tip}
""",

    # ── PLACEMENTS ────────────────────────────────
    "placement roadmap": """
🚀 PLACEMENT PREPARATION COMPLETE ROADMAP
══════════════════════════════════════════

📅 YEAR-WISE TIMELINE:

  📍 2ND YEAR:
  → Learn DSA fundamentals
  → Build 2-3 good projects
  → Start competitive programming
  → Get first internship

  📍 3RD YEAR:
  → Deep DSA (LeetCode 150+ problems)
  → Strong internship at reputable company
  → System design basics
  → Build full-stack project

  📍 4TH YEAR (Placement Season):

  ROUND 1: APTITUDE TEST
  → Quantitative, Logical Reasoning, Verbal
  → Practice: IndiaBix, PrepInsta, RS Aggarwal

  ROUND 2: CODING ROUND
  → 2-3 coding problems in 60-90 min
  → DSA knowledge + speed + accuracy

  ROUND 3: TECHNICAL INTERVIEW (2-3 rounds)
  → DSA problems + CS fundamentals
  → OOP, OS, DBMS, CN concepts
  → Your projects (they WILL ask in detail!)

  ROUND 4: HR INTERVIEW
  → "Tell me about yourself" (prepare 2-minute pitch)
  → "Why this company?" (research the company!)
  → Salary negotiation

🎯 TARGET COMPANIES:
  Tier 1: Google, Microsoft, Amazon, Adobe
  Tier 2: Flipkart, Swiggy, Zomato, Paytm
  Tier 3: TCS, Infosys, Wipro, Cognizant

{tip}
""",

    "technical interview tips": """
💡 TECHNICAL INTERVIEW CRACKING GUIDE
═══════════════════════════════════════

🧠 WHAT TO STUDY:

  DSA (50% of questions):
  ✅ Arrays, Strings, Linked Lists
  ✅ Trees, Graphs, Heaps
  ✅ Dynamic Programming (most asked!)
  ✅ Binary Search, Two Pointers

  COMPUTER SCIENCE FUNDAMENTALS:
  ✅ OOP: Inheritance, Polymorphism, Encapsulation, Abstraction
  ✅ OS: Deadlock, Scheduling, Memory Management, Threads
  ✅ DBMS: SQL queries, Normalization, Transactions, Indexing
  ✅ CN: TCP/IP, HTTP/HTTPS, DNS, OSI Model

  PROJECTS:
  ✅ Know your project inside-out
  ✅ Prepare: "What challenges did you face?"
  ✅ Prepare: "How would you scale this?"
  ✅ Prepare: "What would you do differently?"

🗣️  DURING THE INTERVIEW:

  PROBLEM-SOLVING APPROACH (SPEAK ALOUD):
  1. Understand the problem (ask clarifying questions)
  2. State your approach before coding
  3. Write clean, readable code
  4. Test with examples (edge cases!)
  5. Optimize if time permits

⚡ COMMON MISTAKES:
  ❌ Jumping to code without thinking
  ❌ Staying silent (always think aloud)
  ❌ Giving up on hard problems
  ❌ Not testing your code

{tip}
""",

    "hr interview tips": """
🤝 HR INTERVIEW MASTERY GUIDE
═══════════════════════════════

❓ TOP HR QUESTIONS & BEST ANSWERS:

  Q: "Tell me about yourself."
  → 30-second pitch: Name → College → Skills → Projects → Goal
  → Example: "I'm [Name], a final-year CSE student from [College].
     I specialize in Python and have built 3 full-stack projects.
     I'm passionate about solving real-world problems with technology."

  Q: "Why do you want to join this company?"
  → Research the company's mission, products, and culture
  → Connect your skills to their needs
  → Show genuine enthusiasm (not generic answers!)

  Q: "What is your greatest weakness?"
  → Pick a REAL weakness that you're actively improving
  → Example: "I used to procrastinate, but I now use time-blocking
     and it's transformed my productivity."

  Q: "Where do you see yourself in 5 years?"
  → Show ambition but stay realistic
  → Align your answer with the company's growth

  Q: "Why should we hire you?"
  → Skills + Projects + Attitude + Cultural fit
  → "I bring [skill], as demonstrated in [project], and I'm committed
     to growing with [company]."

🎭 BEHAVIORAL QUESTIONS (STAR METHOD):
  Situation → Task → Action → Result

  Example: "Tell me about a team challenge you overcame."
  → "During our hackathon (S), we had to build an app in 24 hours (T).
     I organized the team into frontend/backend (A), and we won 2nd place (R)."

{tip}
""",

    # ── AI CAREERS ────────────────────────────────
    "what is ai": """
🤖 ARTIFICIAL INTELLIGENCE — COMPLETE GUIDE
════════════════════════════════════════════

📖 DEFINITION:
  Artificial Intelligence (AI) is the science of building computer
  systems that can perform tasks that normally require human intelligence
  — like understanding language, recognizing images, making decisions,
  and solving complex problems.

🧠 TYPES OF AI:

  1. NARROW AI (Current AI):
     → Designed for ONE specific task
     → Examples: ChatGPT, Siri, Google Search, Netflix recommendations
     → This is what exists today

  2. GENERAL AI (Future):
     → Can perform ANY intellectual task like a human
     → Does NOT exist yet — active research area

  3. SUPER AI (Theoretical):
     → More intelligent than all humans combined
     → Only in science fiction (for now)

🔬 AI SUBFIELDS:
  • Machine Learning (ML) → Systems that learn from data
  • Deep Learning (DL)   → Neural networks (brain-inspired)
  • NLP                  → Understanding human language
  • Computer Vision      → Understanding images/video
  • Robotics             → Physical AI systems

🌍 AI IN YOUR DAILY LIFE:
  • Google Search (ranking algorithm)
  • YouTube/Netflix (recommendation engine)
  • Gmail (spam filter)
  • Swiggy/Zomato (delivery optimization)
  • Banking (fraud detection)
  • Healthcare (disease detection)

💼 AI JOB MARKET:
  Average AI Engineer salary: ₹12-30 LPA (India)
  Global average: $120,000-$200,000/year

{tip}
""",

    "ai roadmap": """
🤖 AI/ML CAREER ROADMAP FOR ENGINEERING STUDENTS
══════════════════════════════════════════════════

📍 PHASE 1: MATHEMATICS (Month 1-2)
  ✅ Linear Algebra (vectors, matrices, eigenvalues)
  ✅ Statistics & Probability (distributions, Bayes theorem)
  ✅ Calculus (derivatives, gradients — for backprop)
  📦 Resource: 3Blue1Brown YouTube (free, visual)

📍 PHASE 2: PYTHON FOR DATA SCIENCE (Month 2-3)
  ✅ NumPy (numerical computing)
  ✅ Pandas (data manipulation)
  ✅ Matplotlib/Seaborn (visualization)
  ✅ Scikit-learn (classical ML)
  📦 Resource: Kaggle Learn (free, hands-on)

📍 PHASE 3: MACHINE LEARNING (Month 4-6)
  ✅ Supervised Learning (Regression, Classification)
  ✅ Unsupervised Learning (Clustering, Dimensionality Reduction)
  ✅ Model Evaluation (overfitting, underfitting, cross-validation)
  ✅ Feature Engineering
  📦 Resource: Andrew Ng ML Course (Coursera)

📍 PHASE 4: DEEP LEARNING (Month 7-9)
  ✅ Neural Networks (perceptrons, activation functions)
  ✅ CNNs (image classification)
  ✅ RNNs/LSTMs (sequence data)
  ✅ Transformers (the backbone of ChatGPT)
  📦 Resource: fast.ai, deeplearning.ai

📍 PHASE 5: GENERATIVE AI (Month 10-12)
  ✅ Large Language Models (LLMs)
  ✅ Prompt Engineering
  ✅ Fine-tuning models
  ✅ RAG (Retrieval Augmented Generation)
  ✅ LangChain, HuggingFace

🎯 PORTFOLIO PROJECTS:
  → House Price Predictor
  → Image Classifier
  → Sentiment Analyzer
  → Chatbot (like this one!)
  → Real-time Object Detector

{tip}
""",

    "best ai tools": """
🛠️  TOP AI TOOLS EVERY STUDENT SHOULD KNOW IN 2024
═════════════════════════════════════════════════

📝 WRITING & RESEARCH:
  • ChatGPT          → Brainstorming, explanation, writing
  • Claude           → Analysis, coding, long documents
  • Perplexity AI    → Real-time research with citations
  • Notion AI        → Note-taking & document creation

💻 CODING:
  • GitHub Copilot   → AI code completion (free for students!)
  • Cursor AI        → AI-powered code editor
  • Tabnine          → Code suggestions in any editor
  • Replit AI        → Build apps with AI assistance

🎨 DESIGN:
  • Midjourney       → AI image generation (professional quality)
  • Canva AI         → Design with AI features
  • Remove.bg        → Background removal instantly
  • Udio/Suno        → AI music generation

📊 PRODUCTIVITY:
  • Otter.ai         → Meeting transcription
  • Gamma.app        → AI-powered presentations
  • Beautiful.ai     → Smart slide design
  • Taskade          → AI project management

🧪 FOR ENGINEERING PROJECTS:
  • Teachable Machine → Train ML models (no code needed!)
  • Google Colab      → Free GPU for ML experiments
  • HuggingFace       → Pre-trained models hub
  • Weights & Biases  → ML experiment tracking

⚡ PRO TIP: Knowing how to USE these tools is itself a career skill!

{tip}
""",

    "what is generative ai": """
✨ GENERATIVE AI — THE TECHNOLOGY CHANGING EVERYTHING
═══════════════════════════════════════════════════════

📖 DEFINITION:
  Generative AI is a type of artificial intelligence that can CREATE
  new content — text, images, audio, video, and code — that has never
  existed before, based on patterns learned from training data.

🔑 KEY EXAMPLES:
  • ChatGPT → Generates human-like text conversations
  • DALL-E  → Generates realistic images from text descriptions
  • Suno    → Generates songs from text prompts
  • Sora    → Generates realistic videos from text
  • GitHub Copilot → Generates code suggestions

⚙️  HOW IT WORKS (SIMPLIFIED):
  1. Massive amounts of data are fed to the AI (billions of text/images)
  2. The AI learns statistical patterns in this data
  3. When given a prompt, it generates new content that fits the pattern
  4. Transformers architecture + attention mechanism make this possible

🌍 IMPACT ON INDUSTRIES:
  • Healthcare: Generating drug compounds & medical reports
  • Education: Personalized learning content
  • Entertainment: AI movies, music, games
  • Coding: AI writes 40-80% of code at some companies
  • Legal: Document drafting and analysis

💼 CAREER OPPORTUNITIES IN GEN AI:
  • Prompt Engineer         → ₹15-40 LPA
  • LLM Engineer            → ₹20-50 LPA
  • AI Product Manager      → ₹25-60 LPA
  • ML Research Scientist   → ₹30-80+ LPA

📚 START LEARNING:
  → fast.ai (free)
  → DeepLearning.AI specializations
  → HuggingFace documentation

{tip}
""",

    # ── PRODUCTIVITY ─────────────────────────────
    "productivity tips": """
⚡ PRODUCTIVITY SYSTEM FOR ENGINEERING STUDENTS
═══════════════════════════════════════════════

🎯 THE 5-SYSTEM APPROACH:

  SYSTEM 1: TIME BLOCKING
  → Assign specific tasks to specific time slots
  → Morning: Deep work (coding/studying)
  → Afternoon: Classes & lab work
  → Evening: Review & light practice

  SYSTEM 2: WEEKLY REVIEW (Every Sunday, 30 min)
  → What went well this week?
  → What needs improvement?
  → What are my top 3 goals for next week?

  SYSTEM 3: THE MIT METHOD (Most Important Tasks)
  → Every morning, identify 3 Most Important Tasks
  → Complete these before anything else
  → Don't touch social media until MITs are done

  SYSTEM 4: ENERGY MANAGEMENT
  → High energy: Solve hard problems
  → Medium energy: Study theory
  → Low energy: Email, admin tasks

  SYSTEM 5: DIGITAL MINIMALISM
  → Remove social media apps from study devices
  → Use website blockers (Cold Turkey, Freedom app)
  → Designate phone-free study hours

📱 PRODUCTIVITY APPS:
  • Notion      → Notes + Project planning
  • Todoist     → Task management
  • Forest      → Focus timer (plants a tree!)
  • Google Cal  → Time blocking

{tip}
""",

    "time management": """
⏰ TIME MANAGEMENT FOR ENGINEERING STUDENTS
════════════════════════════════════════════

📊 THE ENGINEERING STUDENT'S TIME AUDIT:
  24 hours/day breakdown:
  → Sleep:    8 hours (non-negotiable!)
  → Classes:  6 hours (average)
  → Study:    4 hours (self-directed)
  → Projects: 1 hour
  → Health:   1 hour (exercise/food)
  → Fun:      2 hours
  → Admin:    1 hour (email, planning)
  → TOTAL: 23 hours | 1 hour buffer ✅

🗓️  WEEKLY SCHEDULE TEMPLATE:

  MONDAY-FRIDAY:
  6:00  → Wake up, exercise
  8:00  → Classes begin
  1:00  → Lunch + short break
  2:00  → Lab/practical
  4:00  → Self-study (core subjects)
  6:00  → Coding / Projects
  8:00  → Dinner + relaxation
  10:00 → Light reading / review
  11:00 → Sleep

  SATURDAY:
  Morning: Weekly revision + assignments
  Afternoon: Personal projects
  Evening: Rest and recharge

  SUNDAY:
  Morning: Weekly planning
  Afternoon: Coding practice (LeetCode)
  Evening: Rest + prepare for Monday

🔑 TIME MANAGEMENT RULES:
  1. Plan the next day the night before (10 minutes)
  2. Start the hardest task first (eat the frog!)
  3. Use "dead time" productively (commuting = podcasts)
  4. Batch similar tasks (reply all emails at once)

{tip}
""",

    "avoid procrastination": """
🧠 HOW TO DEFEAT PROCRASTINATION FOREVER
══════════════════════════════════════════

🔬 WHY WE PROCRASTINATE (The Science):
  Procrastination is NOT laziness — it's emotion regulation.
  Your brain avoids tasks that cause: Anxiety, Boredom, Self-doubt,
  Fear of failure, or Perfectionism.

⚔️  5 PROVEN ANTI-PROCRASTINATION TACTICS:

  1. THE 2-MINUTE RULE
     If it takes less than 2 minutes, do it immediately.
     "I'll just open the textbook" → You've already started!

  2. IMPLEMENTATION INTENTIONS
     Instead of: "I'll study physics today"
     Write: "I'll study Physics Chapter 3 from 4 PM to 5 PM in my room"
     Specific plans are 3x more likely to happen.

  3. REDUCE STARTING FRICTION
     • Keep your laptop open to the task
     • Close social media tabs
     • Put your phone in another room
     • Have your notes/books already on the desk

  4. THE POMODORO HACK
     Set a timer for just 5 minutes.
     "I'll work for only 5 minutes" → Usually leads to 25+ min

  5. ACCOUNTABILITY PARTNER
     Share your daily goals with a friend.
     Public commitment = higher follow-through

🚫 PROCRASTINATION TRIGGERS TO AVOID:
  → Social media notifications
  → Comfortable bed while "studying"
  → Vague task descriptions ("study math" vs "solve 5 integrals")
  → Waiting for "the right mood" (it never comes)

{tip}
""",

    # ── STUDENT LIFE ──────────────────────────────
    "stress management": """
😌 STRESS MANAGEMENT FOR ENGINEERING STUDENTS
══════════════════════════════════════════════

💡 FIRST: Understand that stress is NORMAL.
   Engineering is hard. Exams are stressful.
   The goal is not zero stress — it's MANAGEABLE stress.

🧘 PROVEN STRESS MANAGEMENT TECHNIQUES:

  IMMEDIATE (When stressed NOW):
  • Box Breathing: Inhale 4s → Hold 4s → Exhale 4s → Hold 4s
  • 5-4-3-2-1 Method: Name 5 things you see, 4 you hear, 3 you touch
  • Take a 10-minute walk (most underrated stress reliever)

  DAILY HABITS:
  ✅ 7-8 hours of sleep (most important!)
  ✅ Exercise 3x per week minimum
  ✅ Eat real meals (avoid skipping food)
  ✅ Talk to friends/family regularly
  ✅ Practice gratitude (3 things daily)
  ✅ Limit social media (source of comparison stress)

  STUDY-RELATED STRESS:
  ✅ Break big tasks into tiny steps
  ✅ Accept imperfection — done is better than perfect
  ✅ Compare yourself only to yesterday's version of you
  ✅ Celebrate small wins

🆘 WHEN TO SEEK HELP:
  If stress feels overwhelming for 2+ weeks:
  → Talk to college counselor
  → Talk to a trusted professor or mentor
  → Call iCall: 9152987821 (free mental health helpline - India)

❤️  Remember: Your mental health > your CGPA.

{quote}
""",

    "motivation": """
🔥 ULTIMATE MOTIVATION GUIDE FOR ENGINEERING STUDENTS
═══════════════════════════════════════════════════════

💭 WHEN MOTIVATION FADES (It will. That's normal.):

  The truth about motivation:
  "Motivation is what gets you started. Habit is what keeps you going."
  — Jim Ryun

  Don't wait for motivation to START.
  START, and motivation will follow.

🌟 WHY YOUR JOURNEY MATTERS:
  You are in engineering — one of the most demanding and rewarding paths.
  Every concept you struggle with, every problem you solve,
  every late night you push through...
  ...is building a version of you that most people will never become.

📖 STORIES THAT INSPIRE:
  • Jeff Bezos worked in a garage → Amazon (world's largest retailer)
  • Mark Zuckerberg dropped out → Facebook (3 billion users)
  • Sundar Pichai — IIT Kharagpur grad → CEO of Google
  • Satya Nadella — MANIPAL grad → CEO of Microsoft

  Your college, your background, your CGPA — none of it is your destiny.
  Your WORK ETHIC is.

⚡ DAILY MOTIVATION RITUALS:
  ✅ Read 10 pages of an inspiring book each morning
  ✅ Listen to motivational podcasts during commute
  ✅ Write down 3 things you're grateful for each night
  ✅ Review your goals every Sunday
  ✅ Surround yourself with people who push you forward

{quote}
""",

    "college life tips": """
🎓 HOW TO MAKE THE MOST OF YOUR COLLEGE LIFE
══════════════════════════════════════════════

🏆 COLLEGE IS NOT JUST ABOUT MARKS. It's about growth.

  ACADEMICS (40% of college life):
  ✅ Aim for 7.5+ CGPA — enough to get shortlisted everywhere
  ✅ Clear all exams — no backlogs
  ✅ Build relationships with 2-3 professors (mentors)

  SKILLS (40% of college life):
  ✅ Learn to code proficiently
  ✅ Join technical clubs (Coding Club, Robotics, AI)
  ✅ Participate in hackathons (win or lose — you learn)
  ✅ Do at least 2 internships

  SOCIAL (20% of college life):
  ✅ Join 1-2 cultural/sports activities
  ✅ Build genuine friendships (not just contacts)
  ✅ Develop communication and leadership skills
  ✅ Travel when possible

🚫 THINGS TO AVOID:
  ❌ Spending all 4 years only studying (no skills!)
  ❌ Spending all 4 years only partying (no results!)
  ❌ Comparing your journey to others
  ❌ Negative friend groups

💡 THE 40-40-20 RULE:
  40% Studies | 40% Skills | 20% Fun
  This balance = dream placement + great memories

{tip}
""",

    # ── CAREER GUIDANCE ───────────────────────────
    "i want to become software engineer": """
💻 COMPLETE ROADMAP TO BECOME A SOFTWARE ENGINEER
══════════════════════════════════════════════════

🎯 SKILLS REQUIRED:

  TECHNICAL SKILLS:
  ✅ Programming (Python/Java/C++)
  ✅ Data Structures & Algorithms
  ✅ System Design (for senior roles)
  ✅ Databases (SQL + NoSQL)
  ✅ Version Control (Git/GitHub)
  ✅ Basics of Cloud (AWS/Azure/GCP)
  ✅ One framework (React/Django/Spring)

  SOFT SKILLS:
  ✅ Problem-solving mindset
  ✅ Communication (technical writing)
  ✅ Team collaboration
  ✅ Adaptability & continuous learning

📅 4-YEAR COLLEGE PLAN:

  Year 1: Learn Python/C++ | Build basics | First projects
  Year 2: DSA + Web/App Dev | First internship | GitHub
  Year 3: Advanced DSA + Projects | Strong internship
  Year 4: Full interview prep | 100+ LeetCode | Apply everywhere

💼 SALARY EXPECTATIONS (India):
  • Fresher (Tier 3 company): ₹3-6 LPA
  • Fresher (Tier 2 company): ₹8-15 LPA
  • Fresher (Tier 1 company): ₹20-50 LPA
  • After 3 years experience: ₹20-40 LPA
  • Senior Engineer (7+ yrs): ₹40-80+ LPA

🏢 TOP COMPANIES TO TARGET:
  FAANG+: Google, Meta, Amazon, Netflix, Apple, Microsoft
  Indian Unicorns: Flipkart, Swiggy, Razorpay, CRED, Zepto
  MNCs: Salesforce, Adobe, Intuit, Cisco, IBM

{tip}
""",

    "future skills": """
🔮 FUTURE SKILLS FOR ENGINEERING STUDENTS (2024-2030)
══════════════════════════════════════════════════════

🚀 SKILLS THAT WILL DOMINATE THE NEXT DECADE:

  AI & MACHINE LEARNING:
  → Every industry is being transformed by AI
  → Even if you don't become an AI engineer,
    understanding AI will give you a massive advantage
  → Learn: Python + ML basics + Prompt Engineering

  CLOUD COMPUTING:
  → 94% of companies use cloud services
  → Top platforms: AWS, Azure, Google Cloud
  → Certifications are highly valued (AWS Solutions Architect)

  CYBERSECURITY:
  → 3.5 million unfilled cybersecurity jobs globally
  → Every digital system needs security
  → Learn: Ethical hacking, network security, cryptography

  WEB3 & BLOCKCHAIN:
  → Decentralized finance, NFTs, Smart contracts
  → Learn: Solidity (Ethereum), Web3.js

  DATA ENGINEERING:
  → Every company runs on data
  → Learn: SQL, Spark, Kafka, Airflow, dbt

  EDGE COMPUTING & IoT:
  → Autonomous vehicles, smart cities, wearables
  → Physical meets digital

💡 TRANSFERABLE SKILLS THAT NEVER EXPIRE:
  • Problem solving
  • Critical thinking
  • Communication
  • Learning how to learn

{tip}
""",

    # ── PROJECT HELP ─────────────────────────────
    "project ideas": """
🏗️  BEST PROJECT IDEAS FOR ENGINEERING STUDENTS
═══════════════════════════════════════════════

🔵 BEGINNER PROJECTS:
  1. Personal Portfolio Website
  2. Calculator App
  3. To-Do List Application
  4. Number Guessing Game
  5. Basic Quiz Application

🟡 INTERMEDIATE PROJECTS:
  1. Weather App (API integration)
  2. Expense Tracker with graphs
  3. Blog Website (CRUD operations)
  4. Movie Recommendation System
  5. Student Management System
  6. College Survival Chatbot (like THIS one!) 🤖

🔴 ADVANCED PROJECTS:
  1. E-commerce Website (React + Django)
  2. Real-time Chat Application (WebSockets)
  3. Face Detection System (OpenCV)
  4. Resume Scanner with AI
  5. Sentiment Analysis Dashboard
  6. Stock Price Predictor
  7. IoT Home Automation System

🏆 HACKATHON-WINNING IDEAS:
  1. AI-powered disaster response coordinator
  2. Mental health monitoring app
  3. Agricultural disease detection using mobile
  4. Real-time sign language translator
  5. Smart waste management system

💡 PROJECT SELECTION TIPS:
  • Pick something that solves a REAL problem
  • Make it visually appealing (UI matters!)
  • Add unique features beyond the basics
  • Document everything with a great README

{tip}
""",

    "hackathon tips": """
🏆 HOW TO WIN HACKATHONS — INSIDER GUIDE
═════════════════════════════════════════

⚡ BEFORE THE HACKATHON:
  ✅ Form a diverse team (1 frontend + 1 backend + 1 design + 1 presenter)
  ✅ Research previous winners from that hackathon
  ✅ Prepare your development environment in advance
  ✅ Bring chargers, extensions, snacks, and comfort items!

🎯 DURING THE HACKATHON:

  FIRST 2 HOURS:
  → Brainstorm problems → pick 1 clear problem
  → Define your solution in ONE sentence
  → Assign roles immediately
  → Set up GitHub repo and communication channel

  MIDDLE PHASE:
  → Build MVP (Minimum Viable Product) first
  → Don't aim for perfection — aim for working demo
  → Check in with teammates every 2 hours

  FINAL 2 HOURS:
  → Polish the demo (remove bugs from demo flow)
  → Prepare a 3-minute pitch
  → Create 5-slide presentation
  → Practice demo once

🎤 WINNING PITCH STRUCTURE (3 minutes):
  1. The Problem (30 sec) — Make judges feel the pain
  2. Your Solution (60 sec) — Demo it LIVE
  3. How It Works (30 sec) — Technical stack
  4. Business Potential (30 sec) — Market size
  5. Team (30 sec) — Why YOU will win

🏅 WHAT JUDGES LOOK FOR:
  Innovation > Perfection
  Working Demo > Beautiful Code
  Clear Problem > Complex Solution

{tip}
""",

    # ── UTILITY COMMANDS ──────────────────────────
    "date": "UTILITY",
    "time": "UTILITY",

    "help": """
📋 COLLEGE SURVIVAL ASSISTANT PRO — COMMAND MENU
══════════════════════════════════════════════════

👋 GREETINGS:
   hi, hello, hey, good morning, good evening

📚 ACADEMICS:
   study tips          → Master study techniques
   exam tips           → Ace your exams
   viva tips           → Crush viva interviews
   how to improve cgpa → CGPA improvement guide
   how to avoid backlogs → Stay on track
   best study technique → Science-backed methods
   semester preparation → Semester success plan

💻 CODING:
   what is programming  → Programming basics
   python roadmap       → Python learning path
   dsa roadmap          → DSA complete guide
   coding roadmap       → Year-wise coding plan
   leetcode tips        → Problem-solving mastery
   github tips          → GitHub for students
   best coding websites → Top learning platforms

🏗️  PROJECTS:
   project ideas        → 20+ project ideas
   hackathon tips       → Win hackathons

🎯 INTERNSHIPS:
   internship roadmap   → Get your first internship
   resume tips          → Craft a winning resume
   linkedin tips        → LinkedIn optimization

🚀 PLACEMENTS:
   placement roadmap     → Complete placement guide
   technical interview tips → Crack tech interviews
   hr interview tips     → Win HR rounds

🤖 AI CAREERS:
   what is ai           → AI explained simply
   ai roadmap           → AI learning path
   best ai tools        → Top AI tools to know
   what is generative ai → Gen AI guide

⚡ PRODUCTIVITY:
   productivity tips    → Performance system
   time management      → Schedule mastery
   avoid procrastination → Beat procrastination

😌 STUDENT LIFE:
   stress management    → Handle exam stress
   motivation           → Get inspired
   college life tips    → Make most of college

💼 CAREER:
   i want to become software engineer → SE roadmap
   future skills        → Skills for 2030

🔧 UTILITY:
   date                 → Today's date
   time                 → Current time
   help                 → This menu

❌ EXIT:
   bye / exit / quit    → End conversation

💡 TIP: Type any topic naturally! I'll find the best response for you.
""",
}


# ──────────────────────────────────────────────
# UTILITY FUNCTIONS
# ──────────────────────────────────────────────

def get_greeting():
    """Return time-based greeting."""
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        return "Good Morning ☀️"
    elif 12 <= hour < 17:
        return "Good Afternoon 🌤️"
    elif 17 <= hour < 21:
        return "Good Evening 🌙"
    else:
        return "Good Night 🌟 (You should be sleeping!)"


def get_random_quote():
    """Return a random motivational quote."""
    return random.choice(MOTIVATIONAL_QUOTES)


def get_random_tip():
    """Return a random productivity tip."""
    return random.choice(PRODUCTIVITY_TIPS)


def get_date_time(query):
    """Handle date and time utility commands."""
    now = datetime.datetime.now()
    if query == "date":
        return f"""
📅 TODAY'S DATE
═══════════════
  Date: {now.strftime('%A, %B %d, %Y')}
  Day:  {now.strftime('%A')}
  Week: Week {now.strftime('%W')} of {now.year}

💡 Study Reminder: How many days until your next exam?
   Plan accordingly! Every day counts. 📚
"""
    elif query == "time":
        return f"""
⏰ CURRENT TIME
════════════════
  Time:     {now.strftime('%I:%M %p')}
  24-hour:  {now.strftime('%H:%M')}
  {get_greeting()}

💡 Time Tip: {get_random_tip()}
"""


def process_input(user_input):
    """
    Core processing function — maps user input to a response.
    Uses keyword matching with if-elif-else chain.
    """
    # Normalize input
    query = user_input.strip().lower()

    # Remove common question words for better matching
    query = query.replace("?", "").replace("!", "").strip()
    query = query.replace("what is ", "what is ").replace("how to ", "how to ")

    # ── UTILITY COMMANDS ──────────────────
    if query in ["date"]:
        return get_date_time("date")

    if query in ["time"]:
        return get_date_time("time")

    # ── EXIT COMMANDS ─────────────────────
    if query in ["bye", "exit", "quit", "goodbye", "see you"]:
        return None  # Signal to exit

    # ── DIRECT DICTIONARY LOOKUP ──────────
    if query in RESPONSES:
        response = RESPONSES[query]
        # Fill in dynamic content
        response = response.replace("{quote}", get_random_quote())
        response = response.replace("{tip}", get_random_tip())
        return response

    # ── KEYWORD-BASED MATCHING ────────────
    # Check for partial keyword matches in more complex queries

    if any(word in query for word in ["hi", "hello", "hey", "hii", "helo"]):
        if "morning" in query:
            resp = RESPONSES["good morning"]
        elif "evening" in query or "night" in query:
            resp = RESPONSES["good evening"]
        elif "hello" in query:
            resp = RESPONSES["hello"]
        elif "hey" in query:
            resp = RESPONSES["hey"]
        else:
            resp = RESPONSES["hi"]
        return resp.replace("{quote}", get_random_quote()).replace("{tip}", get_random_tip())

    if "cgpa" in query or "gpa" in query or "marks" in query or "grade" in query:
        resp = RESPONSES["how to improve cgpa"]
        return resp.replace("{tip}", get_random_tip())

    if "backlog" in query:
        resp = RESPONSES["how to avoid backlogs"]
        return resp.replace("{tip}", get_random_tip())

    if "study" in query and "tip" in query:
        resp = RESPONSES["study tips"]
        return resp.replace("{tip}", get_random_tip())

    if "exam" in query:
        resp = RESPONSES["exam tips"]
        return resp.replace("{tip}", get_random_tip())

    if "viva" in query:
        resp = RESPONSES["viva tips"]
        return resp.replace("{tip}", get_random_tip())

    if "semester" in query:
        resp = RESPONSES["semester preparation"]
        return resp.replace("{tip}", get_random_tip())

    if "dsa" in query or "data structure" in query or "algorithm" in query:
        resp = RESPONSES["dsa roadmap"]
        return resp.replace("{tip}", get_random_tip())

    if "python" in query and "road" in query:
        resp = RESPONSES["python roadmap"]
        return resp.replace("{tip}", get_random_tip())

    if "python" in query:
        resp = RESPONSES["python roadmap"]
        return resp.replace("{tip}", get_random_tip())

    if "leetcode" in query or "leet" in query:
        resp = RESPONSES["leetcode tips"]
        return resp.replace("{tip}", get_random_tip())

    if "github" in query or "git" in query:
        resp = RESPONSES["github tips"]
        return resp.replace("{tip}", get_random_tip())

    if "coding" in query and "website" in query:
        resp = RESPONSES["best coding websites"]
        return resp.replace("{tip}", get_random_tip())

    if "coding" in query or "programming" in query:
        resp = RESPONSES["coding roadmap"]
        return resp.replace("{tip}", get_random_tip())

    if "project" in query and "idea" in query:
        resp = RESPONSES["project ideas"]
        return resp.replace("{tip}", get_random_tip())

    if "hackathon" in query:
        resp = RESPONSES["hackathon tips"]
        return resp.replace("{tip}", get_random_tip())

    if "internship" in query and "road" in query:
        resp = RESPONSES["internship roadmap"]
        return resp.replace("{tip}", get_random_tip())

    if "internship" in query:
        resp = RESPONSES["internship roadmap"]
        return resp.replace("{tip}", get_random_tip())

    if "resume" in query or "cv" in query:
        resp = RESPONSES["resume tips"]
        return resp.replace("{tip}", get_random_tip())

    if "linkedin" in query:
        resp = RESPONSES["linkedin tips"]
        return resp.replace("{tip}", get_random_tip())

    if "placement" in query and "road" in query:
        resp = RESPONSES["placement roadmap"]
        return resp.replace("{tip}", get_random_tip())

    if "placement" in query or "job" in query or "campus" in query:
        resp = RESPONSES["placement roadmap"]
        return resp.replace("{tip}", get_random_tip())

    if "technical interview" in query or "tech interview" in query:
        resp = RESPONSES["technical interview tips"]
        return resp.replace("{tip}", get_random_tip())

    if "hr interview" in query or "hr round" in query:
        resp = RESPONSES["hr interview tips"]
        return resp.replace("{tip}", get_random_tip())

    if "generative ai" in query or "gen ai" in query or "genai" in query:
        resp = RESPONSES["what is generative ai"]
        return resp.replace("{tip}", get_random_tip())

    if "machine learning" in query or " ml " in query:
        resp = RESPONSES["ai roadmap"]
        return resp.replace("{tip}", get_random_tip())

    if "ai road" in query or "ai career" in query:
        resp = RESPONSES["ai roadmap"]
        return resp.replace("{tip}", get_random_tip())

    if "ai tool" in query or "best ai" in query:
        resp = RESPONSES["best ai tools"]
        return resp.replace("{tip}", get_random_tip())

    if "what is ai" in query or "artificial intelligence" in query:
        resp = RESPONSES["what is ai"]
        return resp.replace("{tip}", get_random_tip())

    if "productivity" in query:
        resp = RESPONSES["productivity tips"]
        return resp.replace("{tip}", get_random_tip())

    if "time management" in query or "manage time" in query:
        resp = RESPONSES["time management"]
        return resp.replace("{tip}", get_random_tip())

    if "procrastinat" in query or "lazy" in query:
        resp = RESPONSES["avoid procrastination"]
        return resp.replace("{tip}", get_random_tip())

    if "stress" in query or "anxiety" in query or "mental" in query:
        resp = RESPONSES["stress management"]
        return resp.replace("{quote}", get_random_quote()).replace("{tip}", get_random_tip())

    if "motivat" in query or "inspire" in query or "depressed" in query or "sad" in query:
        resp = RESPONSES["motivation"]
        return resp.replace("{quote}", get_random_quote()).replace("{tip}", get_random_tip())

    if "college life" in query or "hostel" in query:
        resp = RESPONSES["college life tips"]
        return resp.replace("{tip}", get_random_tip())

    if "software engineer" in query or "sde" in query:
        resp = RESPONSES["i want to become software engineer"]
        return resp.replace("{tip}", get_random_tip())

    if "future skill" in query or "skill" in query and "future" in query:
        resp = RESPONSES["future skills"]
        return resp.replace("{tip}", get_random_tip())

    if "help" in query or "command" in query or "menu" in query:
        return RESPONSES["help"]

    if "quote" in query or "motivat" in query:
        return f"""
✨ YOUR DAILY MOTIVATION
══════════════════════════
{get_random_quote()}

🔥 Keep going. You're doing better than you think.
{get_random_tip()}
"""

    # ── UNKNOWN COMMAND ───────────────────
    return f"""
❓ HMM, I DIDN'T QUITE CATCH THAT
══════════════════════════════════

I couldn't find a perfect match for: "{user_input}"

💡 Try one of these:

  📚 ACADEMICS  → study tips | exam tips | how to improve cgpa
  💻 CODING     → python roadmap | dsa roadmap | leetcode tips
  🚀 PLACEMENT  → placement roadmap | technical interview tips
  🎯 INTERNSHIP → internship roadmap | resume tips
  🤖 AI CAREER  → what is ai | ai roadmap | best ai tools
  ⚡ PRODUCTIVE → productivity tips | time management
  😌 WELLBEING  → stress management | motivation

📋 Type 'help' to see ALL available commands.

{get_random_tip()}
"""


def display_welcome():
    """Display the welcome screen."""
    print("\n" + "═" * 65)
    print("""
  ╔══════════════════════════════════════════════════════════╗
  ║                                                          ║
  ║      🎓  COLLEGE SURVIVAL ASSISTANT PRO  🎓              ║
  ║         Your Smart Engineering Companion                  ║
  ║                                                          ║
  ║   ✔ Academics    ✔ Coding      ✔ Placements             ║
  ║   ✔ Internships  ✔ AI Careers  ✔ Productivity           ║
  ║                                                          ║
  ╚══════════════════════════════════════════════════════════╝
""")
    print("═" * 65)
    print(f"\n  {get_greeting()}")
    print(f"\n  {get_random_quote()}")
    print(f"\n  {get_random_tip()}")
    print("\n" + "═" * 65)
    print("\n  💬 Ask me anything! Type 'help' to see all commands.")
    print("  ❌ Type 'bye' or 'exit' to quit.")
    print("\n" + "─" * 65 + "\n")


def display_quick_menu():
    """Display a short quick-start menu."""
    print("\n  🚀 QUICK COMMANDS:")
    print("  ┌─────────────────────────────────────────────┐")
    print("  │ study tips    │ placement roadmap           │")
    print("  │ dsa roadmap   │ ai roadmap                  │")
    print("  │ python roadmap│ internship roadmap          │")
    print("  │ resume tips   │ productivity tips           │")
    print("  └─────────────────────────────────────────────┘")
    print("  📋 Type 'help' for full command list\n")


# ──────────────────────────────────────────────
# MAIN CHATBOT LOOP
# ──────────────────────────────────────────────

def main():
    """Main entry point — runs the chatbot loop."""
    display_welcome()
    display_quick_menu()

    while True:
        try:
            # Get user input
            user_input = input("  You 👤 → ").strip()

            # Skip empty inputs
            if not user_input:
                print("  💬 Please type something! Type 'help' to see commands.\n")
                continue

            # Process the input
            response = process_input(user_input)

            # Check for exit signal
            if response is None:
                print("\n  🎓 Thanks for using College Survival Assistant Pro!")
                print("  💪 Keep learning, keep growing. You've got this!")
                print(f"\n  {get_random_quote()}")
                print("\n  Goodbye! 👋\n")
                print("═" * 65 + "\n")
                break

            # Display response
            print("\n  🤖 Assistant →")
            print(response)
            print("─" * 65 + "\n")

        except KeyboardInterrupt:
            print("\n\n  👋 Exiting... Good luck with your studies!")
            break


# ──────────────────────────────────────────────
# ENTRY POINT
# ──────────────────────────────────────────────

if __name__ == "__main__":
    main()
