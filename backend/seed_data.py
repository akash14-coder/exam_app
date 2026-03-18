import os, sys, django

# Setup Django
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from exams.models import Exam, ExamDate
from resources.models import Resource
from quiz.models import Question
from news.models import NewsAlert

# ── EXAMS ──────────────────────────────────────

exams_data = [
    {
        "name": "SSC CGL (Combined Graduate Level)",
        "category": "CENTRAL",
        "conducting_body": "Staff Selection Commission",
        "eligibility": "Bachelor's degree from a recognized university. Age: 18-32 years.",
        "syllabus": "Tier I: General Intelligence, English, Quantitative Aptitude, General Awareness\nTier II: Quantitative, English, Statistics\nTier III: Descriptive Paper",
        "vacancies": "7500",
        "official_link": "https://ssc.nic.in",
        "dates": [
            {"date_type": "NOTIFICATION", "date": "2027-03-01"},
            {"date_type": "EXAM", "date": "2027-07-15"},
        ]
    },
    {
        "name": "IBPS PO (Probationary Officer)",
        "category": "BANKING",
        "conducting_body": "Institute of Banking Personnel Selection",
        "eligibility": "Graduate in any discipline. Age: 20-30 years. Indian citizen.",
        "syllabus": "Prelims: English, Quantitative, Reasoning\nMains: English, Data Analysis, Reasoning & Computer, General Awareness\nInterview: 100 marks",
        "vacancies": "4200",
        "official_link": "https://ibps.in",
        "dates": [
            {"date_type": "NOTIFICATION", "date": "2027-06-01"},
            {"date_type": "EXAM", "date": "2027-10-10"},
        ]
    },
    {
        "name": "NEET UG (Medical Entrance)",
        "category": "MEDICAL",
        "conducting_body": "National Testing Agency (NTA)",
        "eligibility": "Class 12 with Physics, Chemistry, Biology. Min 50% marks. Age: 17+.",
        "syllabus": "Physics (45 Qs), Chemistry (45 Qs), Biology (90 Qs)\nTotal: 720 marks, 3 hours 20 minutes\nNCERT syllabus for Class 11 and 12",
        "vacancies": "108000",
        "official_link": "https://neet.nta.nic.in",
        "dates": [
            {"date_type": "APPLICATION", "date": "2027-02-15"},
            {"date_type": "EXAM", "date": "2027-05-04"},
        ]
    },
    {
        "name": "JEE Main (Engineering Entrance)",
        "category": "ENGINEERING",
        "conducting_body": "National Testing Agency (NTA)",
        "eligibility": "Class 12 with Physics, Chemistry, Maths. No age limit.",
        "syllabus": "Physics: Mechanics, Electrodynamics, Optics, Modern Physics\nChemistry: Physical, Organic, Inorganic\nMathematics: Algebra, Calculus, Coordinate Geometry, Trigonometry",
        "vacancies": "45000",
        "official_link": "https://jeemain.nta.nic.in",
        "dates": [
            {"date_type": "EXAM", "date": "2027-01-24"},
        ]
    },
    {
        "name": "NDA (National Defence Academy)",
        "category": "DEFENCE",
        "conducting_body": "Union Public Service Commission (UPSC)",
        "eligibility": "Class 12 pass. Unmarried males. Age: 16.5 - 19.5 years.",
        "syllabus": "Paper I: Mathematics (300 marks)\nPaper II: General Ability Test (600 marks) - English, GK, Physics, Chemistry, Geography, History\nSSB Interview after written exam",
        "vacancies": "400",
        "official_link": "https://upsc.gov.in",
        "dates": [
            {"date_type": "NOTIFICATION", "date": "2027-01-10"},
            {"date_type": "EXAM", "date": "2027-04-13"},
        ]
    },
    {
        "name": "CAT (Common Admission Test)",
        "category": "MANAGEMENT",
        "conducting_body": "Indian Institutes of Management (IIMs)",
        "eligibility": "Bachelor's degree with minimum 50% marks (45% for SC/ST). No age limit.",
        "syllabus": "Verbal Ability & Reading Comprehension (VARC)\nData Interpretation & Logical Reasoning (DILR)\nQuantitative Ability (QA)\nComputer-based test, 2 hours",
        "vacancies": "5000",
        "official_link": "https://iimcat.ac.in",
        "dates": [
            {"date_type": "APPLICATION", "date": "2027-08-01"},
            {"date_type": "EXAM", "date": "2027-11-24"},
        ]
    },
    {
        "name": "GATE (Graduate Aptitude Test in Engineering)",
        "category": "ENGINEERING",
        "conducting_body": "IITs (Rotational basis)",
        "eligibility": "Bachelor's degree in Engineering/Science or Master's in any science subject.",
        "syllabus": "General Aptitude + Subject-specific paper\n29 papers offered\n65 Questions, 100 Marks, 3 hours",
        "vacancies": "N/A",
        "official_link": "https://gate.iitd.ac.in",
        "dates": [
            {"date_type": "EXAM", "date": "2027-02-01"},
        ]
    },
    {
        "name": "CLAT (Common Law Admission Test)",
        "category": "LAW",
        "conducting_body": "Consortium of NLUs",
        "eligibility": "Class 12 with 45% marks (40% for SC/ST). No age limit for UG.",
        "syllabus": "English Language\nCurrent Affairs & General Knowledge\nLegal Reasoning\nLogical Reasoning\nQuantitative Techniques\n150 Questions, 120 minutes",
        "vacancies": "3000",
        "official_link": "https://consortiumofnlus.ac.in",
        "dates": [
            {"date_type": "EXAM", "date": "2027-12-08"},
        ]
    },
]

for exam_info in exams_data:
    dates = exam_info.pop("dates", [])
    exam, created = Exam.objects.get_or_create(name=exam_info["name"], defaults=exam_info)
    if created:
        for d in dates:
            ExamDate.objects.create(exam=exam, **d)
        print(f"  ✅ Created exam: {exam.name}")
    else:
        print(f"  ⏩ Skipped (exists): {exam.name}")

# ── RESOURCES ──────────────────────────────────

resources_data = [
    {"title": "UPSC Prelims Previous Year Papers (2015-2026)", "resource_type": "PDF", "url": "https://upsc.gov.in/examinations/previous-question-papers"},
    {"title": "Indian Polity by M. Laxmikanth - Summary Notes", "resource_type": "PDF", "url": "https://example.com/polity-notes"},
    {"title": "Ancient Indian History - Complete Video Course", "resource_type": "VIDEO", "url": "https://youtube.com/playlist?list=example1"},
    {"title": "SSC CGL Quantitative Aptitude Practice Sets", "resource_type": "PDF", "url": "https://example.com/ssc-quant"},
    {"title": "Banking Awareness for IBPS PO 2027", "resource_type": "ARTICLE", "url": "https://example.com/banking-awareness"},
    {"title": "NEET Biology Chapter-wise Notes (NCERT Based)", "resource_type": "PDF", "url": "https://example.com/neet-bio-notes"},
    {"title": "JEE Main Physics - Mechanics Full Video Series", "resource_type": "VIDEO", "url": "https://youtube.com/playlist?list=example2"},
    {"title": "Current Affairs Monthly Digest - March 2027", "resource_type": "ARTICLE", "url": "https://example.com/current-affairs-march"},
    {"title": "NDA Maths Previous Year Solved Papers", "resource_type": "PDF", "url": "https://example.com/nda-maths"},
]

for res in resources_data:
    obj, created = Resource.objects.get_or_create(title=res["title"], defaults=res)
    if created:
        print(f"  ✅ Created resource: {obj.title}")
    else:
        print(f"  ⏩ Skipped (exists): {obj.title}")

# ── QUIZ QUESTIONS ──────────────────────────────

questions_data = [
    {"subject": "HISTORY", "question_text": "Who founded the Maurya Dynasty?", "option_a": "Ashoka", "option_b": "Chandragupta Maurya", "option_c": "Bindusara", "option_d": "Bimbisara", "correct_answer": "B"},
    {"subject": "POLITY", "question_text": "How many fundamental rights are there in the Indian Constitution?", "option_a": "5", "option_b": "6", "option_c": "7", "option_d": "8", "correct_answer": "B"},
    {"subject": "GEOGRAPHY", "question_text": "Which is the longest river in India?", "option_a": "Yamuna", "option_b": "Godavari", "option_c": "Ganga", "option_d": "Brahmaputra", "correct_answer": "C"},
    {"subject": "ECONOMY", "question_text": "RBI was established in which year?", "option_a": "1935", "option_b": "1947", "option_c": "1950", "option_d": "1929", "correct_answer": "A"},
    {"subject": "SCIENCE", "question_text": "What is the chemical formula of table salt?", "option_a": "NaCl", "option_b": "KCl", "option_c": "CaCl2", "option_d": "NaOH", "correct_answer": "A"},
    {"subject": "CURRENT_AFFAIRS", "question_text": "Which country hosted the G20 summit in 2023?", "option_a": "Japan", "option_b": "India", "option_c": "Indonesia", "option_d": "Brazil", "correct_answer": "B"},
    {"subject": "HISTORY", "question_text": "The Battle of Plassey was fought in which year?", "option_a": "1757", "option_b": "1764", "option_c": "1857", "option_d": "1600", "correct_answer": "A"},
    {"subject": "POLITY", "question_text": "Who is known as the Father of the Indian Constitution?", "option_a": "Mahatma Gandhi", "option_b": "Jawaharlal Nehru", "option_c": "B.R. Ambedkar", "option_d": "Sardar Patel", "correct_answer": "C"},
    {"subject": "GEOGRAPHY", "question_text": "Which Indian state has the largest area?", "option_a": "Madhya Pradesh", "option_b": "Maharashtra", "option_c": "Uttar Pradesh", "option_d": "Rajasthan", "correct_answer": "D"},
    {"subject": "SCIENCE", "question_text": "Vitamin C is also known as?", "option_a": "Retinol", "option_b": "Ascorbic Acid", "option_c": "Thiamine", "option_d": "Tocopherol", "correct_answer": "B"},
]

for q in questions_data:
    obj, created = Question.objects.get_or_create(question_text=q["question_text"], defaults=q)
    if created:
        print(f"  ✅ Created question: {obj.question_text[:50]}...")
    else:
        print(f"  ⏩ Skipped (exists): {obj.question_text[:50]}...")

# ── NEWS ALERTS ──────────────────────────────────

news_data = [
    {"title": "SSC CGL 2027 Notification Released!", "description": "SSC has officially released the CGL 2027 notification. Last date to apply: April 15, 2027.", "is_active": True},
    {"title": "NEET 2027 Registration Open", "description": "NTA has opened the NEET UG 2027 registration portal. Apply before March 20, 2027.", "is_active": True},
    {"title": "IBPS PO Prelims Result Declared", "description": "IBPS has declared the PO Prelims 2026 result. Check your scorecard on ibps.in.", "is_active": True},
]

for n in news_data:
    obj, created = NewsAlert.objects.get_or_create(title=n["title"], defaults=n)
    if created:
        print(f"  ✅ Created news: {obj.title}")
    else:
        print(f"  ⏩ Skipped (exists): {obj.title}")

print("\n🎉 Database seeding complete!")
