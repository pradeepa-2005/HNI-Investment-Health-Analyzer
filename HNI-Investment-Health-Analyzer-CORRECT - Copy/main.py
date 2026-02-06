from src.data_fetcher import get_company_data
from src.health_score import calculate_health_score
from src.visualizer import show_health_chart

company = input("Enter Company Name or Symbol (e.g., NVDA): ")
data = get_company_data(company)
score, pros, cons = calculate_health_score(data)

print("\nCompany Health Score:", score, "%")

print("\nPros:")
for p in pros:
    print("-", p)

print("\nCons:")
for c in cons:
    print("-", c)

show_health_chart(score)
