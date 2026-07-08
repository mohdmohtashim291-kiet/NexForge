from team_task_recommender import TeamTaskRecommender
from document_recommender import DocumentRecommender


def main():

    recommender = TeamTaskRecommender()
    document_engine = DocumentRecommender()

    project_description = """
    Build an AI Powered Organization Management System

    React.js
    Tailwind CSS
    FastAPI
    PostgreSQL
    JWT
    Sentence Transformers
    ChromaDB
    Docker
    """

    result = recommender.recommend_team(project_description)

    print("=" * 80)
    print("AI TEAM RECOMMENDATION SYSTEM")
    print("=" * 80)

    for department, employees in result["recommended_team"].items():

        print(f"\n{department}")
        print("-" * 80)

        if not employees:
            print("No suitable employee found.\n")
            continue

        for rank, employee in enumerate(employees, start=1):

            print(f"{rank}. {employee['employee_name']}")
            print(f"   Employee ID      : {employee['employee_id']}")
            print(f"   Final Score      : {employee['final_score']}%")
            print(f"   Skill Match      : {employee['match_score']}%")
            print(f"   Skill Level      : {employee['average_skill_level']}/5")
            print(f"   Experience       : {employee['experience_years']} years")
            print(f"   Availability     : {employee['availability'] * 100:.0f}%")
            print(f"   Performance      : {employee['performance_score']}")

            print("   Matching Skills")
            for skill in employee["matching_skills"]:
                print(f"      ✓ {skill}")

            if employee["missing_skills"]:
                print("   Missing Skills")
                for skill in employee["missing_skills"]:
                    print(f"      • {skill}")

            if employee["reason"]:
                print("   Why Recommended")
                for reason in employee["reason"]:
                    print(f"      ✓ {reason}")

            print()

    print("=" * 80)
    print("TEAM SUMMARY")
    print("=" * 80)

    print(f"Average Team Score : {result['average_team_score']}%")
    print(f"Estimated Success  : {result['estimated_success']}")

    if result["missing_skills"]:

        print("\nMissing Skills Across Team")

        for skill in result["missing_skills"]:
            print(f" • {skill}")

    task = "Implement JWT Authentication using FastAPI"

    print("\n")
    print("=" * 80)
    print("DOCUMENT RECOMMENDATIONS")
    print("=" * 80)

    documents = document_engine.recommend_documents(task)

    for document in documents:

        print(
            f"{document['title']}   (Score : {document['score']})"
        )


if __name__ == "__main__":
    main()