import json
import os
import random
import numpy as np

from src.domain.value_objects import CategoryEnum, EmbeddingVector, Salary
from src.domain.skills import Skill
from src.domain.vacancies import JobVacancy


SKILL_DEFINITIONS = [
    # Programming Languages (8)
    ("python", "Python", CategoryEnum.PROGRAMMING_LANGUAGE, "DATA_AI"),
    ("sql", "SQL", CategoryEnum.PROGRAMMING_LANGUAGE, "DATA_AI"),
    ("java", "Java", CategoryEnum.PROGRAMMING_LANGUAGE, "BACKEND"),
    ("cpp", "C++", CategoryEnum.PROGRAMMING_LANGUAGE, "SYSTEMS"),
    ("javascript", "JavaScript", CategoryEnum.PROGRAMMING_LANGUAGE, "WEB"),
    ("typescript", "TypeScript", CategoryEnum.PROGRAMMING_LANGUAGE, "WEB"),
    ("r", "R", CategoryEnum.PROGRAMMING_LANGUAGE, "DATA_AI"),
    ("scala", "Scala", CategoryEnum.PROGRAMMING_LANGUAGE, "DATA_AI"),
    # Frameworks (7)
    ("fastapi", "FastAPI", CategoryEnum.FRAMEWORK, "BACKEND"),
    ("django", "Django", CategoryEnum.FRAMEWORK, "BACKEND"),
    ("react", "React", CategoryEnum.FRAMEWORK, "WEB"),
    ("pytorch", "PyTorch", CategoryEnum.FRAMEWORK, "DATA_AI"),
    ("tensorflow", "TensorFlow", CategoryEnum.FRAMEWORK, "DATA_AI"),
    ("spark", "Apache Spark", CategoryEnum.FRAMEWORK, "DATA_AI"),
    ("spring", "Spring Boot", CategoryEnum.FRAMEWORK, "BACKEND"),
    # Databases (5)
    ("postgresql", "PostgreSQL", CategoryEnum.DATABASE, "BACKEND"),
    ("mongodb", "MongoDB", CategoryEnum.DATABASE, "BACKEND"),
    ("redis", "Redis", CategoryEnum.DATABASE, "BACKEND"),
    ("snowflake", "Snowflake", CategoryEnum.DATABASE, "DATA_AI"),
    ("elasticsearch", "Elasticsearch", CategoryEnum.DATABASE, "BACKEND"),
    # Cloud & DevOps (5)
    ("docker", "Docker", CategoryEnum.CLOUD_DEVOPS, "DEVOPS"),
    ("kubernetes", "Kubernetes", CategoryEnum.CLOUD_DEVOPS, "DEVOPS"),
    ("aws", "AWS", CategoryEnum.CLOUD_DEVOPS, "DEVOPS"),
    ("linux", "Linux", CategoryEnum.CLOUD_DEVOPS, "DEVOPS"),
    ("terraform", "Terraform", CategoryEnum.CLOUD_DEVOPS, "DEVOPS"),
    # Data & AI / Tools (5)
    ("git", "Git", CategoryEnum.TOOL, "DEVOPS"),
    ("airflow", "Apache Airflow", CategoryEnum.DATA_AI, "DATA_AI"),
    ("mlops", "MLOps", CategoryEnum.DATA_AI, "DATA_AI"),
    ("scikit_learn", "Scikit-Learn", CategoryEnum.DATA_AI, "DATA_AI"),
    ("graphql", "GraphQL", CategoryEnum.TOOL, "WEB"),
]

CLUSTER_CENTROIDS = {
    "DATA_AI": np.random.RandomState(101).normal(0.5, 0.2, 128),
    "BACKEND": np.random.RandomState(102).normal(-0.3, 0.2, 128),
    "WEB": np.random.RandomState(103).normal(0.1, 0.2, 128),
    "DEVOPS": np.random.RandomState(104).normal(-0.5, 0.2, 128),
    "SYSTEMS": np.random.RandomState(105).normal(0.8, 0.2, 128),
}


def generate_mock_data(
    output_path: str = "src/mock/mock_data.json", seed: int = 42
) -> tuple[list[JobVacancy], list[Skill]]:
    """
    Generates reproducible synthetic dataset mock_data.json.
    Fixed random seeds ensure scientific reproducibility.
    """
    random.seed(seed)
    np.random.seed(seed)

    # 1. Generate Skills with Normalized Embedding Vectors in R^128
    skills: list[Skill] = []
    skill_map: dict[str, Skill] = {}

    for slug, name, cat, cluster in SKILL_DEFINITIONS:
        centroid = CLUSTER_CENTROIDS[cluster]
        noise = np.random.normal(0, 0.1, 128)
        raw_vec = centroid + noise
        norm = np.linalg.norm(raw_vec)
        unit_vec = tuple(float(x) for x in (raw_vec / norm))

        emb = EmbeddingVector(vector=unit_vec)
        skill = Skill(id=slug, name=name, category=cat, embedding=emb)
        skills.append(skill)
        skill_map[slug] = skill

    # 2. Generate Vacancies (100) using Zipf Frequencies & Log-Normal Salaries
    # Zipf weights over M = 30 skills (s = 1.1)
    num_skills = len(skills)
    ranks = np.arange(1, num_skills + 1)
    zipf_probs = (1.0 / (ranks**1.1))
    zipf_probs /= zipf_probs.sum()

    vacancies: list[JobVacancy] = []

    # Reference parameters: median ~ $45,000 USD (mu = ln(45000) approx 10.7144), sigma = 0.35
    mu_sal = np.log(45000.0)
    sigma_sal = 0.35

    companies = ["Google", "Meta", "Amazon", "Microsoft", "Netflix", "Uber", "Stripe", "Databricks", "Snowflake", "StartupX"]
    titles_by_cluster = {
        "DATA_AI": ["Data Engineer", "Machine Learning Engineer", "Data Scientist", "AI Researcher"],
        "BACKEND": ["Backend Engineer", "Software Developer", "API Engineer", "Systems Architect"],
        "WEB": ["Frontend Engineer", "Fullstack Engineer", "Web Developer"],
        "DEVOPS": ["DevOps Engineer", "Cloud Infrastructure Engineer", "SRE"],
        "SYSTEMS": ["Systems Engineer", "Embedded Engineer", "C++ Developer"],
    }

    for i in range(1, 101):
        vac_id = f"vac-{i:03d}"
        
        # Pick 2 to 6 skills weighted by Zipf + co-occurrence correlation
        # Primary skill sampled according to Zipf probabilities
        primary_idx = np.random.choice(num_skills, p=zipf_probs)
        primary_slug, _, _, cluster = SKILL_DEFINITIONS[primary_idx]
        
        chosen_skills = {primary_slug}

        # Cluster companion skills (higher probability of co-occurring skills from same cluster)
        same_cluster_slugs = [s[0] for s in SKILL_DEFINITIONS if s[3] == cluster and s[0] != primary_slug]
        other_slugs = [s[0] for s in SKILL_DEFINITIONS if s[3] != cluster]

        num_extra = random.randint(1, 5)
        for _ in range(num_extra):
            if same_cluster_slugs and random.random() < 0.6:
                chosen_skills.add(random.choice(same_cluster_slugs))
            else:
                chosen_skills.add(random.choice(other_slugs))

        # Log-Normal salary sampling
        amount = float(np.random.lognormal(mu_sal, sigma_sal))
        # Ensure positive realistic salary
        amount = round(max(15000.0, amount), 2)

        company = random.choice(companies)
        title = random.choice(titles_by_cluster[cluster])

        vacancy = JobVacancy(
            id=vac_id,
            title=title,
            company=company,
            salary=Salary(amount=amount),
            skill_ids=frozenset(chosen_skills),
            location="Remote" if random.random() < 0.7 else "Hybrid",
            experience_level=random.choice(["Junior", "Mid", "Senior", "Lead"]),
        )
        vacancies.append(vacancy)

    # 3. Export to JSON artifact
    data_json = {
        "skills": [
            {
                "id": s.id,
                "name": s.name,
                "category": s.category.value,
                "embedding": list(s.embedding.vector),
            }
            for s in skills
        ],
        "vacancies": [
            {
                "id": v.id,
                "title": v.title,
                "company": v.company,
                "salary": {"amount": v.salary.amount, "currency": v.salary.currency},
                "skill_ids": list(v.skill_ids),
                "location": v.location,
                "experience_level": v.experience_level,
                "posted_date": v.posted_date.isoformat(),
            }
            for v in vacancies
        ],
    }

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data_json, f, indent=2)

    return vacancies, skills
