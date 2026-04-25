# ==========================================
# PROFESSIONAL GROWTH PROJECT
# FINAL CLEAN VERSION (Professor Ready)
# ESCO Match + Missing Skills + Courses
# No Duplicates Version
# ==========================================

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ==========================================
# STEP 1: LOAD FILES
# ==========================================

file = "Professional_growth_exercise.xlsx"

jobs = pd.read_excel(file, sheet_name="Jobs")
skills = pd.read_excel(file, sheet_name="Skills")
courses = pd.read_excel(file, sheet_name="Courses")

esco = pd.read_csv("skills_en.csv", encoding="utf-8")

print("Files Loaded Successfully")

# ==========================================
# STEP 2: CLEAN DATA
# ==========================================

skills["Skill"] = skills["Skill"].astype(str).str.strip()
skills["SkillUri"] = skills["SkillUri"].astype(str).str.strip().str.lower()

courses["Corso"] = courses["Corso"].astype(str).str.strip()
courses["SkillUri"] = courses["SkillUri"].astype(str).str.strip().str.lower()

esco["preferredLabel"] = esco["preferredLabel"].astype(str).str.strip()

# ==========================================
# STEP 3: ESCO SKILL MATCHING
# ==========================================

my_skills = skills["Skill"].tolist()
my_uri = skills["SkillUri"].tolist()
esco_skills = esco["preferredLabel"].tolist()

all_text = my_skills + esco_skills

vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(all_text)

my_vectors = vectors[:len(my_skills)]
esco_vectors = vectors[len(my_skills):]

similarity = cosine_similarity(my_vectors, esco_vectors)

results = []

for i, skill in enumerate(my_skills):
    best_index = similarity[i].argmax()
    score = similarity[i][best_index]

    results.append({
        "SkillUri": my_uri[i],
        "Excel Skill": skill,
        "ESCO Match": esco_skills[best_index],
        "Score": round(score, 3)
    })

esco_df = pd.DataFrame(results)

esco_df.to_excel(
    "step1_esco_skill_matching.xlsx",
    index=False
)

print("step1_esco_skill_matching.xlsx created")

# ==========================================
# STEP 4: TARGET JOB
# ==========================================

target_job = "Data Analyst"

job_skill_map = {
    "Data Analyst": [
        "Python",
        "SQL",
        "Excel",
        "Statistics",
        "Power BI",
        "Tableau",
        "Data Visualization"
    ],
    "Accountant": [
        "Excel",
        "Accounting",
        "Financial Reporting"
    ],
    "3D animator": [
        "3D Modelling",
        "Animation",
        "Blender",
        "Maya"
    ]
}

required_skills = job_skill_map.get(target_job, [])

job_df = pd.DataFrame({
    "Target Job": [target_job] * len(required_skills),
    "Required Skill": required_skills
})

job_df.to_excel(
    "step2_job_skill_matching.xlsx",
    index=False
)

print("step2_job_skill_matching.xlsx created")

# ==========================================
# STEP 5: CANDIDATE CURRENT SKILLS
# ==========================================

candidate_skills = ["Python", "Excel"]

missing_skills = []

for skill in required_skills:
    if skill.lower() not in [c.lower() for c in candidate_skills]:
        missing_skills.append(skill)

print("Missing Skills:", missing_skills)

# ==========================================
# STEP 6: COURSE RECOMMENDATION
# ==========================================

course_results = []

for ms in missing_skills:

    matched_courses = courses[
        courses["Corso"].str.contains(ms, case=False, na=False)
    ]

    # If no exact match, try first word
    if len(matched_courses) == 0:
        first_word = ms.split()[0]

        matched_courses = courses[
            courses["Corso"].str.contains(first_word, case=False, na=False)
        ]

    # Top 5 matches
    matched_courses = matched_courses.head(5)

    if len(matched_courses) > 0:

        for _, row in matched_courses.iterrows():

            course_results.append({
                "Missing Skill": ms,
                "Recommended Course": row["Corso"]
            })

    else:
        course_results.append({
            "Missing Skill": ms,
            "Recommended Course": f"No course found for {ms}"
        })

# ==========================================
# STEP 7: REMOVE DUPLICATES
# ==========================================

course_df = pd.DataFrame(course_results)

course_df = course_df.drop_duplicates()

# ==========================================
# STEP 8: SAVE FINAL FILE
# ==========================================

course_df.to_excel(
    "step3_course_recommendations.xlsx",
    index=False
)

print("step3_course_recommendations.xlsx created")

# ==========================================
# FINAL MESSAGE
# ==========================================

print("\nPROJECT COMPLETED SUCCESSFULLY")
print("Files Created:")
print("1. step1_esco_skill_matching.xlsx")
print("2. step2_job_skill_matching.xlsx")
print("3. step3_course_recommendations.xlsx")
