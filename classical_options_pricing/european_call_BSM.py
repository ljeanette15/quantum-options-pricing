"""

Pricing European call options using Black-Scholes-Model

BSM:

value of a call option for a non-dividend-paying underlying in terms of BS parameters:

C(St, t) = N(d1) * St - N(d2) * PV(K)

    with 
    
    d1 = (1 / (sigma * sqrt(T - t)))(ln(St/K) + (r + sigma^2/2)(T - t))
    d2 = d1 - sigma * sqrt(T - t)
    PV(K) = K * exp(r * (T - t))


    N(): the cumulutive distribution function of the standard normal distribution
    T - t: the time to maturity
    St: the spot price of the underlying
    K: the strike price
    r: the risk-free rate
    sigma: the volatility of returns of the underlying


Monte-Carlo simulation:

Given current price at t=0 is S0, the asset price at time T can be expressed as

St = S0 * exp[(r - sigma^2 / 2) * t + sigma * Wt]

where WT follows the normal distribution with mean 0 and variance T.

The payoff of the option is max(S_T - K, 0), so we need to simulate the price at time T
    
"""

import numpy as np
from scipy.stats import norm


def call_payoff_at_time(t, S0, r, sigma):

    Wt = np.random.normal(loc=0, scale=np.sqrt(t))

    St = S0 * np.exp((r - 0.5 * sigma**2) * t + sigma * Wt)

    payoff = max(St - K, 0)

    return np.exp(-r * T) * payoff


def call_monte_carlo(num_sims, T, r, sigma, S0, K):

    prices = []

    for i in range(num_sims):

        prices.append(call_payoff_at_time(T, S0, r, sigma))

    price = np.average(prices)
    std_error = np.std(prices) / np.sqrt(num_sims)

    return price, std_error



if __name__ == '__main__':

    print("Using BSM to price exactly:")

    K = 100      # Strike price
    r = 0.02     # Annual rate
    sigma = 0.2  # Volatility
    T = 0.5      # Time to maturity (in years)
    S0 = 102     # Current price

    # call option

    d1 = (np.log(S0 / K) + (r + sigma ** 2 / 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    phimd1 = norm.cdf(d1)
    phimd2 = norm.cdf(d2)
    
    price = S0 * phimd1 - K * np.exp(-r * T) * phimd2

    print("Price: ", price)


    print("Using Monte-Carlo simulation:")

    price, std_error = call_monte_carlo(1000000, T, r, sigma, S0, K)

    print(f"Price: {price}")
    print(f"Variance: {std_error}")

    
