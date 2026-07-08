from typing import Dict, Any


class RiskPredictionEngine:
    """
    AI Risk Prediction Engine

    Predicts project delay risk based on:
    1. Deadline Proximity
    2. Completion Percentage
    3. Team Activity
    4. Pending Workload

    Maximum Risk Score = 100
    """

    def __init__(self):
        self.WEIGHT_DEADLINE = 35
        self.WEIGHT_PROGRESS = 30
        self.WEIGHT_ACTIVITY = 20
        self.WEIGHT_WORKLOAD = 15

        self.SAFE_DAYS = 14
        self.MAX_INACTIVE_DAYS = 7
        self.MAX_PENDING_TASKS = 10

    # ---------------------------------------------------------
    # Deadline Risk
    # ---------------------------------------------------------

    def calculate_deadline_risk(self, days_left: int) -> float:
        if days_left <= 1:
            return self.WEIGHT_DEADLINE

        if days_left >= self.SAFE_DAYS:
            return 0

        factor = (self.SAFE_DAYS - days_left) / (self.SAFE_DAYS - 1)
        return round(factor * self.WEIGHT_DEADLINE, 2)

    # ---------------------------------------------------------
    # Progress Risk
    # ---------------------------------------------------------

    def calculate_progress_risk(self, completion_percentage: float) -> float:
        completion_percentage = max(0, min(100, completion_percentage))

        factor = (100 - completion_percentage) / 100
        return round(factor * self.WEIGHT_PROGRESS, 2)

    # ---------------------------------------------------------
    # Activity Risk
    # ---------------------------------------------------------

    def calculate_activity_risk(self, days_inactive: int) -> float:
        if days_inactive <= 0:
            return 0

        if days_inactive >= self.MAX_INACTIVE_DAYS:
            return self.WEIGHT_ACTIVITY

        factor = days_inactive / self.MAX_INACTIVE_DAYS
        return round(factor * self.WEIGHT_ACTIVITY, 2)

    # ---------------------------------------------------------
    # Workload Risk
    # ---------------------------------------------------------

    def calculate_workload_risk(self, pending_tasks: int) -> float:
        if pending_tasks <= 0:
            return 0

        if pending_tasks >= self.MAX_PENDING_TASKS:
            return self.WEIGHT_WORKLOAD

        factor = pending_tasks / self.MAX_PENDING_TASKS
        return round(factor * self.WEIGHT_WORKLOAD, 2)

    # ---------------------------------------------------------
    # Final Prediction
    # ---------------------------------------------------------

    def predict_project_risk(
        self,
        days_left: int,
        completion_percentage: float,
        days_inactive: int,
        num_pending_tasks: int,
    ) -> Dict[str, Any]:

        deadline_risk = self.calculate_deadline_risk(days_left)
        progress_risk = self.calculate_progress_risk(completion_percentage)
        activity_risk = self.calculate_activity_risk(days_inactive)
        workload_risk = self.calculate_workload_risk(num_pending_tasks)

        total_score = round(
            deadline_risk
            + progress_risk
            + activity_risk
            + workload_risk
        )

        total_score = min(100, total_score)

        # -----------------------------
        # Risk Level
        # -----------------------------

        if total_score >= 70:
            risk_level = "High"
        elif total_score >= 30:
            risk_level = "Medium"
        else:
            risk_level = "Low"

        # -----------------------------
        # Estimated Delay
        # -----------------------------

        if total_score >= 70:
            estimated_delay = "More than 5 Days"
        elif total_score >= 50:
            estimated_delay = "3 - 5 Days"
        elif total_score >= 30:
            estimated_delay = "1 - 2 Days"
        else:
            estimated_delay = "On Schedule"

        # -----------------------------
        # Reasons
        # -----------------------------

        reasons = []

        if days_left <= 3:
            reasons.append(
                f"Only {days_left} day(s) remaining before the deadline."
            )

        if completion_percentage < 50:
            reasons.append(
                f"Project completion is only {completion_percentage}%."
            )

        if days_inactive >= 3:
            reasons.append(
                f"No progress updates for {days_inactive} day(s)."
            )

        if num_pending_tasks >= 5:
            reasons.append(
                f"{num_pending_tasks} pending task(s) remaining."
            )

        if not reasons:
            if total_score >= 30:
                reasons.append(
                    "Moderate risk detected due to combined project factors."
                )
            else:
                reasons.append(
                    "No significant project risks detected."
                )

        # -----------------------------
        # Suggestions
        # -----------------------------

        suggestions = []

        if days_left <= 3:
            suggestions.append(
                "Prioritize critical tasks or consider extending the deadline."
            )

        if completion_percentage < 50:
            suggestions.append(
                "Assign additional team members to improve completion speed."
            )

        if days_inactive >= 3:
            suggestions.append(
                "Resume daily progress updates and monitor project status."
            )

        if num_pending_tasks >= 5:
            suggestions.append(
                "Redistribute pending tasks among available team members."
            )

        if not suggestions:
            suggestions.append(
                "Project is progressing well. Continue regular monitoring."
            )

        # -----------------------------
        # Return Result
        # -----------------------------

        return {
            "total_risk_score": total_score,
            "risk_percentage": f"{total_score}%",
            "risk_level": risk_level,
            "estimated_delay": estimated_delay,
            "risk_metrics": {
                "deadline_risk": deadline_risk,
                "progress_risk": progress_risk,
                "activity_risk": activity_risk,
                "workload_risk": workload_risk,
            },
            "reasons": reasons,
            "suggestions": suggestions,
        }


# ---------------------------------------------------------
# Demo
# ---------------------------------------------------------

if __name__ == "__main__":

    engine = RiskPredictionEngine()

    result = engine.predict_project_risk(
        days_left=1,
        completion_percentage=20,
        days_inactive=5,
        num_pending_tasks=6,
    )

    print("=" * 60)
    print("PROJECT RISK REPORT")
    print("=" * 60)

    print(f"Risk Score      : {result['total_risk_score']}")
    print(f"Risk Percentage : {result['risk_percentage']}")
    print(f"Risk Level      : {result['risk_level']}")
    print(f"Estimated Delay : {result['estimated_delay']}")

    print("\nRisk Breakdown")
    print("-" * 60)

    for metric, value in result["risk_metrics"].items():
        print(f"{metric.replace('_', ' ').title():20}: {value}")

    print("\nReasons")
    print("-" * 60)

    for reason in result["reasons"]:
        print(f"• {reason}")

    print("\nSuggestions")
    print("-" * 60)

    for suggestion in result["suggestions"]:
        print(f"✓ {suggestion}")