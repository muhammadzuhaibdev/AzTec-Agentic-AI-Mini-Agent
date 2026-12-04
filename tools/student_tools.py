from agents import function_tool
from pymongo.errors import DuplicateKeyError, PyMongoError
from config.database import students_collection

@function_tool
def create_student(name: str, email: str, course: str) -> str:
    """Create a new student record.

    Args:
        name: Student's full name.
        email: Student's email address.
        course: Student's enrolled course.

    Returns:
        A message describing the result.
    """
    student = {
        "name": name.strip(),
        "email": email.strip().lower(),
        "course": course.strip(),
    }

    try:
        result = students_collection.insert_one(student)

        return f"Student created successfully. ID: {result.inserted_id}"

    except DuplicateKeyError:
        return "A student with this email already exists."

    except PyMongoError:
        return "Unable to create student due to a database error."


@function_tool
def find_students(search_text: str = "") -> str:
    """Find students by name, email, or course.

    Args:
        search_text: Search term, or empty text to list students.

    Returns:
        Matching student records.
    """
    try:
        query = {}

        if search_text.strip():
            search_term = search_text.strip()

            query = {
                "$or": [
                    {"name": {"$regex": search_term, "$options": "i"}},
                    {"email": {"$regex": search_term, "$options": "i"}},
                    {"course": {"$regex": search_term, "$options": "i"}},
                ]
            }

        students = list(students_collection.find(query).limit(50))

        if not students:
            return "No student records found."

        for student in students:
            student["_id"] = str(student["_id"])

        return str(students)

    except PyMongoError:
        return "Unable to find students due to a database error."


@function_tool
def update_student(
    email: str,
    new_name: str = "",
    new_course: str = "",
) -> str:
    """Update a student's name or course.

    Args:
        email: Existing student email.
        new_name: New name, or empty to keep unchanged.
        new_course: New course, or empty to keep unchanged.

    Returns:
        A message describing the update result.
    """
    updated_fields = {}

    if new_name.strip():
        updated_fields["name"] = new_name.strip()

    if new_course.strip():
        updated_fields["course"] = new_course.strip()

    if not updated_fields:
        return "Please provide a new name or course."

    try:
        result = students_collection.update_one(
            {"email": email.strip().lower()},
            {"$set": updated_fields},
        )

        if result.matched_count == 0:
            return "No student found with this email."

        if result.modified_count == 0:
            return "Student information is already up to date."

        return "Student updated successfully."

    except PyMongoError:
        return "Unable to update student due to a database error."


@function_tool
def delete_student(email: str, confirmed: bool) -> str:
    """Delete a student after confirmation.

    Args:
        email: Student's email address.
        confirmed: True only after user confirmation.

    Returns:
        A message describing the deletion result.
    """
    if not confirmed:
        return "Deletion cancelled. User confirmation is required."

    try:
        result = students_collection.delete_one(
            {"email": email.strip().lower()}
        )

        if result.deleted_count == 0:
            return "No student found with this email."

        return "Student deleted successfully."

    except PyMongoError:
        return "Unable to delete student due to a database error."