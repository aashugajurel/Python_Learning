def create_student(name: str, score: float) -> dict:
    return {"name": name.strip(), "score": score}


def find_student(records: list[dict], name: str) -> dict | None:
    target = name.strip().lower()
    for student in records:
        if student["name"].lower() == target:
            return student
    return None


def calc_average(records: list[dict]) -> float:
    if not records:
        return 0.0
    total = sum(student["score"] for student in records)
    return total / len(records)


def get_grade(score: float) -> str:
    if score >= 90:
        return "A+"
    if score >= 80:
        return "A"
    if score >= 70:
        return "B+"
    if score >= 60:
        return "B"
    return "F"


def prompt_score(prompt: str) -> float | None:
    raw = input(prompt).strip()
    try:
        score = float(raw)
    except ValueError:
        print("Invalid input : Enter a number.")
        return None

    if not (0 <= score <= 100):
        print("Invalid Range.")
        return None

    return score


def add_student_flow(records: list[dict]) -> None:
    name = input("Student name : ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    if find_student(records, name) is not None:
        print("Student already exist.")
        return

    score = prompt_score("Score (0-100): ")
    if score is None:
        return
    records.append(create_student(name, score))
    print(f"Added {name}")


def update_score_flow(records: list[dict]) -> None:
    name = input("Student name to update : ").strip()
    student = find_student(records, name)
    if student is None:
        print("Student not found.")
        return

    score = prompt_score("New score (0-100):")
    if score is None:
        return

    student["score"] = score
    print(f"Updated {student['name']}'s score.")


def display_records(records: list[dict]) -> None:
    if not records:
        print("No records yet.")
        return

    print("\n Records  : ")
    for student in records:
        grade = get_grade(student["score"])
        print(f"{student['name']}:{student['score']:.2f}({grade})")

    avg = calc_average(records)
    print(f"Class Average : {avg:.2f}({get_grade(avg)})")


def print_menu() -> None:
    print("\n1. Add student")
    print("2. Update score")
    print("3. View records & average")
    print("4. Exit")


def main() -> None:
    records: list[dict] = []

    while True:
        print_menu()
        choice = input("Choose option (1-4):").strip()

        if choice == "1":
            add_student_flow(records)
        elif choice == "2":
            update_score_flow(records)
        elif choice == "3":
            display_records(records)
        elif choice == "4":
            print("Goodbye !")
            break
        else:
            print("Invalid choice . Pick betn 1-4.")


if __name__ == "__main__":
    main()