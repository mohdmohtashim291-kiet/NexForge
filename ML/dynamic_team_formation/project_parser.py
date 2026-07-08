import re
from difflib import get_close_matches


class ProjectParser:

    def __init__(self):

        self.skill_map = {

            "Frontend": {

                "React.js": [
                    "react",
                    "react.js",
                    "frontend",
                    "frontend developer",
                    "javascript framework"
                ],

                "JavaScript": [
                    "javascript",
                    "js"
                ],

                "HTML": [
                    "html",
                    "html5"
                ],

                "CSS": [
                    "css",
                    "css3",
                    "styling"
                ],

                "Tailwind CSS": [
                    "tailwind",
                    "tailwind css"
                ],

                "Next.js": [
                    "next",
                    "nextjs",
                    "next.js"
                ]
            },

            "Backend": {

                "Python": [
                    "python"
                ],

                "FastAPI": [
                    "fastapi",
                    "api",
                    "backend",
                    "backend developer"
                ],

                "Flask": [
                    "flask"
                ],

                "Django": [
                    "django"
                ],

                "JWT": [
                    "jwt",
                    "authentication",
                    "token"
                ],

                "REST API": [
                    "rest",
                    "rest api"
                ],

                "PostgreSQL": [
                    "postgresql",
                    "postgres",
                    "database"
                ],

                "MySQL": [
                    "mysql"
                ],

                "MongoDB": [
                    "mongodb",
                    "mongo"
                ]
            },

            "Machine Learning": {

                "Machine Learning": [
                    "machine learning",
                    "ml"
                ],

                "AI": [
                    "ai",
                    "artificial intelligence"
                ],

                "Sentence Transformers": [
                    "sentence transformers",
                    "embedding"
                ],

                "Whisper": [
                    "whisper",
                    "speech recognition"
                ],

                "ChromaDB": [
                    "chromadb",
                    "vector database",
                    "vector db"
                ],

                "Scikit-learn": [
                    "scikit",
                    "scikit-learn"
                ],

                "TensorFlow": [
                    "tensorflow"
                ],

                "PyTorch": [
                    "pytorch"
                ]
            },

            "DevOps": {

                "Docker": [
                    "docker",
                    "container",
                    "containers"
                ],

                "Kubernetes": [
                    "kubernetes",
                    "k8s"
                ],

                "AWS": [
                    "aws",
                    "amazon web services"
                ],

                "Linux": [
                    "linux"
                ],

                "CI/CD": [
                    "ci/cd",
                    "pipeline",
                    "github actions"
                ]
            },

            "Testing": {

                "Pytest": [
                    "pytest"
                ],

                "JUnit": [
                    "junit"
                ],

                "Selenium": [
                    "selenium"
                ],

                "Automation Testing": [
                    "automation testing",
                    "test automation"
                ]
            },

            "UI/UX": {

                "Figma": [
                    "figma"
                ],

                "UI Design": [
                    "ui design"
                ],

                "UX Research": [
                    "ux research"
                ],

                "Wireframing": [
                    "wireframe",
                    "wireframing"
                ]
            }

        }

    def extract_required_skills(self, project_description):

        text = project_description.lower()

        result = {}

        words = re.findall(r"[a-zA-Z0-9.+#-]+", text)

        for department, skills in self.skill_map.items():

            detected = []

            for actual_skill, keywords in skills.items():

                found = False

                for keyword in keywords:

                    keyword = keyword.lower()

                    if keyword in text:
                        found = True
                        break

                    matches = get_close_matches(
                        keyword,
                        words,
                        n=1,
                        cutoff=0.85
                    )

                    if matches:
                        found = True
                        break

                if found:
                    detected.append(actual_skill)

            if detected:
                result[department] = detected

        return result