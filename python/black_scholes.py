"""Closed-form Black-Scholes prices and Greeks for European options."""
from math import exp, log, sqrt
from statistics import NormalDist

N = NormalDist().cdf      # standard normal CDF
n = NormalDist().pdf      # standard normal PDF


def _d1_d2(S, K, r, sigma, T):
    d1 = (log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * sqrt(T))
    return d1, d1 - sigma * sqrt(T)


def call_price(S, K, r, sigma, T):
    d1, d2 = _d1_d2(S, K, r, sigma, T)
    return S * N(d1) - K * exp(-r * T) * N(d2)


def put_price(S, K, r, sigma, T):
    d1, d2 = _d1_d2(S, K, r, sigma, T)
    return K * exp(-r * T) * N(-d2) - S * N(-d1)


def call_delta(S, K, r, sigma, T):
    d1, _ = _d1_d2(S, K, r, sigma, T)
    return N(d1)


def gamma(S, K, r, sigma, T):
    d1, _ = _d1_d2(S, K, r, sigma, T)
    return n(d1) / (S * sigma * sqrt(T))


def vega(S, K, r, sigma, T):
    d1, _ = _d1_d2(S, K, r, sigma, T)
    return S * n(d1) * sqrt(T)
