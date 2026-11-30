# Vectorise the flux kernel and close the dry-cell boundary leak

## Problem 1 - Python loop in the flux update

The per-cell loop dominates runtime on grids above 512x512. A stencil over the
four faces produces identical results and is cache friendly.

Expected speedup on the 1024x1024 benchmark: 6-9x. Acceptance: identical results
within 1e-9.

## Problem 2 - mass leak at dry/wet boundaries

A dry cell adjacent to a wet cell currently receives flux without a limiter, so
mass is lost at the boundary. Two changes:

- zero flux into dry cells
- add the mass-balance assertion below to the internal test suite

## Benchmark harness

`tools/mass_balance_check.py` runs a scenario, accumulates inflow minus outflow,
and fails when the relative drift exceeds 0.1 percent over 24 simulated hours.

## Validation plan

| check | criterion |
| :--- | :--- |
| unit tests | all green |
| mass drift, 24 h | below 0.1 percent |
| runtime, 1024x1024 | at least 4x faster than the loop version |
| results | identical within 1e-9 on the no-leak scenario |

## Credit

Substantial code and a numerical fix are the kind of contribution the project
states may be eligible for co-authorship in future JOSS software papers.
