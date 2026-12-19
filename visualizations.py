import matplotlib.pyplot as plt

def plot_returns(returns):
    plt.plot(returns)
    plt.title("Daily Portfolio Returns")
    plt.xlabel("Trading Days")
    plt.ylabel("Return")
    plt.grid(True)
    plt.show()

def plot_cumulative_returns(returns):
    cumulative = (1 + returns).cumprod() - 1
    plt.plot(cumulative)
    plt.title("Cumulative Portfolio Returns")
    plt.xlabel("Trading Days")
    plt.ylabel("Cumulative Return")
    plt.show()
