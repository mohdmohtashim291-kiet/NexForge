class SkillMatcher:

    def calculate_match_score(self, employee, required_skills):
        """
        Calculates:
        - Skill Match Percentage
        - Average Skill Level
        - Matching Skills
        - Missing Skills
        """

        employee_skills = employee.get("skills", {})

        matched_skills = []
        missing_skills = []

        total_required = 0
        total_skill_level = 0

        for department_skills in required_skills.values():

            total_required += len(department_skills)

            for skill in department_skills:

                if skill in employee_skills:

                    matched_skills.append(skill)
                    total_skill_level += employee_skills[skill]

                else:

                    missing_skills.append(skill)

        if total_required == 0:

            return {
                "match_score": 0,
                "average_skill_level": 0,
                "matching_skills": [],
                "missing_skills": []
            }

        match_score = (len(matched_skills) / total_required) * 100

        if matched_skills:
            average_skill_level = total_skill_level / len(matched_skills)
        else:
            average_skill_level = 0

        return {

            "match_score": round(match_score, 2),

            "average_skill_level": round(average_skill_level, 2),

            "matching_skills": matched_skills,

            "missing_skills": missing_skills
        }