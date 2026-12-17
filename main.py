import json
from pathlib import Path

base_dir = Path(__file__).resolve().parent
vacancies_path = base_dir / "vacancies.json"
interesting_vacancies_path = base_dir / "interesting_vacancies.json"

with open(vacancies_path, "r", encoding="utf-8") as input_file:
    vacancies = json.load(input_file)

print(f"Total de vacantes cargadas: {len(vacancies)}")

restricted_terms = ["senior", "semi-senior", "5 años"]
interest_terms = ["python", "software", "remoto", "pereira"]

interesting_vacancies = []

for vacant in vacancies:
    vacancy_full_name = (f"{vacant['titulo']} {vacant['modalidad']} {vacant['descripcion']}").lower()

    restricted = False
    for term in restricted_terms:
        if term in vacancy_full_name:
            restricted = True

    interest = False
    for termino in interest_terms:
        if termino in vacancy_full_name:
            interest = True

    if not restricted and interest:
        interesting_vacancies.append(vacant)

with open(interesting_vacancies_path, "w", encoding="utf-8") as output_file:
    json.dump(interesting_vacancies, output_file, ensure_ascii=False, indent=2)

print(f"Guardadas {len(interesting_vacancies)} vacantes en interesting_vacancies.json")