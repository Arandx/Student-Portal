from django.shortcuts import render

# Create your views here.
def student_info_view(request):
    majors = [
        'Computer Science',
        'Software Engineering',
        'Information Technology',
        'Cybersecurity',
        'Software Development',
    ]

    standings = ["Freshman", "Sophomore", "Junior", "Senior"]
    languages = ["Python", "Java", "C++", "JavaScript", "Ruby", "Go", "Swift"]

    context = {
        "majors": majors,
        "standings": standings,
        "languages": languages,
        "error": None,
        "form_data": {},
    }

    if request.method == "POST":
        student_name = request.POST.get("student_name", "").strip()
        student_id = request.POST.get("student_id", "").strip()
        major = request.POST.get("major", "")
        class_standing = request.POST.get("class_standing", "")
        selected_languages = request.POST.getlist("languages")
        grad_year = request.POST.get("grad_year", "").strip()
        comments = request.POST.get("comments", "").strip()

        context["form_data"] = {
            "student_name": student_name,
            "student_id": student_id,
            "major": major,
            "class_standing": class_standing,
            "languages": selected_languages,
            "grad_year": grad_year,
            "comments": comments,
        }

        if not student_name or not student_id:
            missing = []
            if not student_name:
                missing.append("Student Name")
            if not student_id:
                missing.append("Student ID")
            context["error"] = f"Complete the required fields: {', '.join(missing)}"
            return render(request, "students/student_form.html", context)

        summary_data = {
            "student_name": student_name,
            "student_id": student_id,
            "major": major or "Not specified",
            "class_standing": class_standing or "Not specified",
            "languages": ", ".join(selected_languages) if selected_languages else "Not specified",
            "grad_year": grad_year or "Not specified",
            "comments": comments if comments else "None",
        }
        return render(request, "students/student_summary.html", {"summary": summary_data})

    return render(request, "students/student_form.html", context)

