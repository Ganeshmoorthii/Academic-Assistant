from pathlib import Path
import json

BASE_PATH = Path(__file__).resolve().parents[2] / "knowledge_base" / "json"


def load_json(filename):
    with open(BASE_PATH / filename, "r", encoding="utf-8") as file:
        return json.load(file)


student = load_json("student.json")
results = load_json("results.json")
curriculum = load_json("curriculum.json")
grade_mapping = load_json("grade_mapping.json")
semester_summary = load_json("gpa.json")

# Step 3: lookup table so every result can be enriched with
# subject name, credits, and category from curriculum.json
curriculum_lookup = {
    subject["subject_code"]: subject
    for subject in curriculum
}


def build_subject_documents():
    """Merge results + curriculum + grade_mapping into one document per subject."""
    documents = []
    seen_ids = {}

    for result in results:
        subject_code = result["subject_code"]
        semester = result["semester"]
        subject_info = curriculum_lookup.get(subject_code, {})

        subject_name = subject_info.get("subject_name", "Unknown Subject")
        credits = subject_info.get("credits", "Unknown")
        category = subject_info.get("category") or "N/A"

        grade = result.get("grade", "N/A")
        grade_point = grade_mapping.get(grade, "N/A")
        result_status = result.get("result", "N/A")
        estimated = result.get("estimated", False)

        # results.json has a couple of duplicate (semester, subject_code)
        # rows -- make sure every document still gets a unique id
        base_id = f"sem{semester}-{subject_code}"
        count = seen_ids.get(base_id, 0)
        doc_id = base_id if count == 0 else f"{base_id}-{count + 1}"
        seen_ids[base_id] = count + 1

        text = (
            f"Student Name: {student['name']}\n"
            f"Semester: {semester}\n"
            f"Subject Code: {subject_code}\n"
            f"Subject Name: {subject_name}\n"
            f"Credits: {credits}\n"
            f"Category: {category}\n"
            f"Grade: {grade}\n"
            f"Grade Point: {grade_point}\n"
            f"Result: {result_status}"
        )

        if estimated:
            text += "\nNote: This grade is estimated (not yet officially published)."

        documents.append({
            "id": doc_id,
            "text": text,
            "metadata": {
                "semester": semester,
                "subject_code": subject_code,
                "type": "subject",
                "estimated": estimated,
            }
        })

    return documents


def build_semester_documents():
    """One document per semester summarizing GPA/CGPA/credits."""
    documents = []

    for sem in semester_summary:
        semester = sem["semester"]
        text = (
            f"Semester {semester}\n"
            f"GPA: {sem['gpa']}\n"
            f"CGPA: {sem['cgpa_through_this_semester']}\n"
            f"Credits Registered: {sem['credits_registered']}\n"
            f"Cumulative Credits: {sem['cumulative_credits']}"
        )

        if sem.get("has_estimated_grades"):
            text += "\nNote: This semester includes estimated grades."

        documents.append({
            "id": f"semester-summary-{semester}",
            "text": text,
            "metadata": {
                "semester": semester,
                "type": "semester_summary",
            }
        })

    return documents


def build_student_document():
    """A single document describing the student profile.""" #this is DocString: for others knows this function is for used 
    text = (
        f"Student Name: {student['name']}\n"
        f"Register Number: {student['register_no']}\n"
        f"Branch: {student['branch']}\n"
        f"University: {student['university']}"
    )

    return [{
        "id": "student-profile",
        "text": text,
        "metadata": {
            "type": "student_profile",
        }
    }]


subject_documents = build_subject_documents()
semester_documents = build_semester_documents()
student_document = build_student_document()

documents = subject_documents + semester_documents + student_document


def load_documents():
    """Public entry point for other modules (embedder, ingest, etc.)."""
    return documents


if __name__ == "__main__":
    print(f"Loaded {len(subject_documents)} subject documents")
    print(f"Loaded {len(semester_documents)} semester summary documents")
    print(f"Loaded {len(student_document)} student profile document")
    print(f"Loaded {len(documents)} total documents\n")

    print(documents[0]["text"])
    print()
    print(documents[-1]["text"])
