import sys, pathlib
from math import exp
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "python"))
import black_scholes as bs

S, K, r, sigma, T = 100, 100, 0.05, 0.2, 1.0


def test_textbook_call_value():
    assert abs(bs.call_price(S, K, r, sigma, T) - 10.4506) < 1e-4


def test_textbook_put_value():
    assert abs(bs.put_price(S, K, r, sigma, T) - 5.5735) < 1e-4


def test_put_call_parity():
    lhs = bs.call_price(S, K, r, sigma, T) - bs.put_price(S, K, r, sigma, T)
    assert abs(lhs - (S - K * exp(-r * T))) < 1e-10


def test_delta_matches_finite_difference():
    h = 1e-4
    fd = (bs.call_price(S + h, K, r, sigma, T) - bs.call_price(S - h, K, r, sigma, T)) / (2 * h)
    assert abs(fd - bs.call_delta(S, K, r, sigma, T)) < 1e-6
