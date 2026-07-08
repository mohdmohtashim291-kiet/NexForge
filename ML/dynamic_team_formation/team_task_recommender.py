from employee_loader import EmployeeLoader
from project_parser import ProjectParser
from skill_matcher import SkillMatcher
from scoring import ScoreCalculator


class TeamTaskRecommender:

    def __init__(self):

        self.employee_loader = EmployeeLoader()
        self.project_parser = ProjectParser()
        self.skill_matcher = SkillMatcher()
        self.score_calculator = ScoreCalculator()

    def recommend_team(self, project_description):

        employees = self.employee_loader.load_employees()

        required_skills = self.project_parser.extract_required_skills(
            project_description
        )

        final_team = {}

        overall_missing_skills = []

        for department, skills in required_skills.items():

            candidates = []

            for employee in employees:

                if employee["department"] != department:
                    continue

                skill_result = self.skill_matcher.calculate_match_score(
                    employee,
                    {department: skills}
                )

                final_score = self.score_calculator.calculate_final_score(
                    employee,
                    skill_result
                )

                reasons = []

                if skill_result["average_skill_level"] >= 4.5:
                    reasons.append("Expert level skills")

                if employee["experience_years"] >= 5:
                    reasons.append("Highly experienced")

                if employee["availability"] >= 0.9:
                    reasons.append("High availability")

                if employee["performance_score"] >= 90:
                    reasons.append("Excellent performance")

                if employee["active_projects"] <= 1:
                    reasons.append("Low workload")

                candidates.append({

                    "employee_id": employee["id"],

                    "employee_name": employee["name"],

                    "department": employee["department"],

                    "final_score": final_score,

                    "match_score": skill_result["match_score"],

                    "average_skill_level":
                        skill_result["average_skill_level"],

                    "experience_years":
                        employee["experience_years"],

                    "availability":
                        employee["availability"],

                    "performance_score":
                        employee["performance_score"],

                    "matching_skills":
                        skill_result["matching_skills"],

                    "missing_skills":
                        skill_result["missing_skills"],

                    "reason":
                        reasons

                })

            candidates.sort(
                key=lambda x: x["final_score"],
                reverse=True
            )

            final_team[department] = candidates[:3]

            for c in candidates:

                overall_missing_skills.extend(
                    c["missing_skills"]
                )

        overall_missing_skills = sorted(
            list(set(overall_missing_skills))
        )

        average_score = 0

        total_people = 0

        for dept in final_team.values():

            for emp in dept:

                average_score += emp["final_score"]

                total_people += 1

        if total_people > 0:
            average_score /= total_people

        return {

            "recommended_team": final_team,

            "missing_skills": overall_missing_skills,

            "average_team_score":
                round(average_score, 2),

            "estimated_success":

                "High"
                if average_score >= 80

                else "Medium"
                if average_score >= 60

                else "Low"
        }