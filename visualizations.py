import matplotlib.pyplot as plt

def plot_returns(returns):
    plt.plot(returns)
    plt.title("Daily Portfolio Returns")
    plt.xlabel("Trading Days")
    plt.ylabel("Return")
    plt.grid(True)
    plt.show()
