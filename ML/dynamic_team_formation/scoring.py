class ScoreCalculator:

    def calculate_final_score(self, employee, skill_result):
        """
        Calculate the final recommendation score.

        Weight Distribution:
        --------------------
        Skill Match        : 40%
        Skill Level        : 20%
        Experience         : 15%
        Availability       : 10%
        Performance        : 10%
        Workload           : 5%
        """

        # -------------------------------
        # Skill Match (0 - 100)
        # -------------------------------
        skill_match_score = skill_result["match_score"]

        # -------------------------------
        # Skill Level (1-5 -> 0-100)
        # -------------------------------
        skill_level_score = (
            skill_result["average_skill_level"] / 5
        ) * 100

        # -------------------------------
        # Experience
        # 10 years = Full score
        # -------------------------------
        experience = employee.get("experience_years", 0)

        experience_score = min(experience / 10, 1) * 100

        # -------------------------------
        # Availability
        # -------------------------------
        availability_score = employee.get("availability", 0) * 100

        # -------------------------------
        # Performance
        # -------------------------------
        performance_score = employee.get(
            "performance_score",
            0
        )

        # -------------------------------
        # Workload
        # Fewer projects = Better
        # -------------------------------
        active_projects = employee.get(
            "active_projects",
            0
        )

        workload_score = max(
            0,
            100 - active_projects * 20
        )

        # -------------------------------
        # Final Weighted Score
        # -------------------------------
        final_score = (

            skill_match_score * 0.40 +

            skill_level_score * 0.20 +

            experience_score * 0.15 +

            availability_score * 0.10 +

            performance_score * 0.10 +

            workload_score * 0.05

        )

        return round(final_score, 2)