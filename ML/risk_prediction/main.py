from risk_prediction_engine import RiskPredictionEngine


def display_result(project_name, result):

    print(f"\nPROJECT : {project_name}")
    print("=" * 80)

    print(f"Risk Score      : {result['total_risk_score']}")
    print(f"Risk Percentage : {result['risk_percentage']}")
    print(f"Risk Level      : {result['risk_level']}")
    print(f"Estimated Delay : {result['estimated_delay']}")

    print("\nRisk Breakdown")
    print("-" * 80)

    for metric, value in result["risk_metrics"].items():
        if isinstance(value, float):
            if value.is_integer():
                value = int(value)

        print(f"{metric.replace('_', ' ').title():25}: {value}")


    print("\nReasons")
    print("-" * 80)

    for reason in result["reasons"]:
        print(f"• {reason}")

    print("\nSuggestions")
    print("-" * 80)

    for suggestion in result["suggestions"]:
        print(f"✓ {suggestion}")

    print("\n")


def main():

    engine = RiskPredictionEngine()

    sample_projects = [

        {
            "name": "AI Powered Organization Management System",
            "days_left": 1,
            "completion_percentage": 20,
            "days_inactive": 5,
            "num_pending_tasks": 6,
        },

        {
            "name": "E-Commerce Website",
            "days_left": 10,
            "completion_percentage": 70,
            "days_inactive": 2,
            "num_pending_tasks": 3,
        },

        {
            "name": "Library Management System",
            "days_left": 18,
            "completion_percentage": 90,
            "days_inactive": 0,
            "num_pending_tasks": 1,
        }

    ]

    print("=" * 80)
    print("AI PROJECT RISK PREDICTION SYSTEM")
    print("=" * 80)

    for project in sample_projects:

        result = engine.predict_project_risk(
            days_left=project["days_left"],
            completion_percentage=project["completion_percentage"],
            days_inactive=project["days_inactive"],
            num_pending_tasks=project["num_pending_tasks"],
        )

        display_result(project["name"], result)


if __name__ == "__main__":
    main()