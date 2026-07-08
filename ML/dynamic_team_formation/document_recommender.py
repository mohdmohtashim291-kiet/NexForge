import json
import os


class DocumentRecommender:

    def __init__(self, file_path="documents.json"):

        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.file_path = os.path.join(base_dir, file_path)

        with open(self.file_path, "r", encoding="utf-8") as file:
            self.documents = json.load(file)

    def recommend_documents(self, task):

        task = task.lower()

        recommendations = []

        for document in self.documents:

            score = 0

            for tag in document["tags"]:

                if tag.lower() in task:
                    score += 1

            if score > 0:

                recommendations.append(
                    {
                        "title": document["title"],
                        "score": score
                    }
                )

        recommendations.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        return recommendations