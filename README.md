# Options Pricing Engine

European option pricing three ways: closed-form Black-Scholes, Monte Carlo (C++), and Greeks, with tests that check each one against the others.

## Roadmap
- [x] Black-Scholes closed form + put-call parity test (Python)
- [ ] Monte Carlo pricer in C++ (GBM paths), converging to Black-Scholes
- [ ] Variance reduction: antithetic variates, control variate
- [ ] Greeks by finite differences vs closed form (Delta, Gamma, Vega)
- [ ] GitHub Actions CI + convergence plot in this README

## Run tests
    pip install pytest
    pytest
