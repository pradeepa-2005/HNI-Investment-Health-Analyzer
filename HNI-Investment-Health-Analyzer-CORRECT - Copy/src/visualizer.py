import matplotlib.pyplot as plt
def show_health_chart(score):
    plt.bar(['Health'], [score])
    plt.title('Company Health Score')
    plt.show()
