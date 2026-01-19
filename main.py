def classify_query(query):
    query = query.lower()

    academic_keywords = [
        "exam", "syllabus", "assignment", "marks",
        "attendance", "result", "internal", "subject"
    ]

    admin_keywords = [
        "fee", "fees", "certificate", "id card",
        "admission", "transfer", "bonafide", "hall ticket"
    ]

    career_keywords = [
        "internship", "placement", "job",
        "resume", "career", "training"
    ]

    if any(word in query for word in academic_keywords):
        return "Academic Support"

    elif any(word in query for word in admin_keywords):
        return "Administrative Support"

    elif any(word in query for word in career_keywords):
        return "Career Guidance"

    else:
        return "General Query"


if _name_ == "_main_":
    print("AI Student Support Desk")
    user_query = input("Enter your query: ")
    category = classify_query(user_query)
    print("Query Category:", category)