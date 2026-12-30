# AI portfolio governance in pharmaceutical R&D

**Five proposals. Eight specialist-weeks. CHF 80,000 to invest.** One of the strongest choices turns out to be a simple routing rule. Which AI project should share the budget with it?

This fictional investment review shows how an R&D leadership team can compare proposals, test the assumptions behind them and agree who will own the result. All names, estimates and decisions are illustrative. No employer data or internal processes are reproduced.

![With eight weeks, the evidence brief and routing rules lead at CHF 40,000. With nine, routing and forecast commentary lead at CHF 44,250.](capacity.svg)

## The decision I would put to the committee

Reserve **CHF 70,000 for A and B**. Start with a small test of the evidence brief before committing its full allocation. Keep the remaining CHF 10,000 unallocated. The constraint is specialist time.

| Proposal | Score / 100 | Weeks | Build CHF | Recommendation |
| --- | ---: | ---: | ---: | --- |
| A · Portfolio evidence brief | 84 | 5 | 50,000 | Test how much review time remains after checking sources. |
| B · Route study queries with rules | 76 | 3 | 20,000 | Fund the simpler option. Measure incorrect routing and rework. |
| C · Forecast commentary | 80 | 6 | 60,000 | Keep as the alternative if A disappoints. |
| D · Site update digest | 80 | 2 | 12,000 | Test the existing shared service before funding a second build. |
| E · Research request triage | 100 | 3 | 22,000 | Return to the sponsor. No team has agreed to run it. |

The highest score belongs to a proposal with no owner. Among the eligible options, C offers the largest individual benefit. A and B together make better use of the eight available weeks. The choice changes if adoption falls or capacity increases.

[Read the one-page decision memo](decision.md) · [Inspect the assumptions](portfolio.csv) · [Use the review template](review-template.md)

## How the review works

1. **Check ownership and reuse.** A sponsor identifies a process owner and looks for an existing service. A missing owner or reusable alternative takes the proposal out of the new-build comparison.
2. **Screen for merit.** Score each dimension from 1 to 5 using the anchors below. Use 2 and 4 for intermediate cases. Record the evidence behind each rating. A score of 70 opens the financial review in this example.
3. **Compare feasible combinations.** Keep positive net values, then enumerate the combinations that fit both limits. Rank by net capacity value, breaking ties by lower spend and then lower effort. The committee makes the decision.
4. **Revisit the choice.** A pilot must demonstrate usable capacity and acceptable quality. Before launch, the receiving team signs off on service cost, monitoring, fallback and support. [See the release review for A](https://github.com/Rad1m/responsible-agentic-ai).

| Dimension | Weight | 1 | 3 | 5 |
| --- | ---: | --- | --- | --- |
| Strategic fit | 40% | Local convenience | Agreed team objective | Critical portfolio decision |
| Evidence | 40% | Opinion | Timed sample | Repeated comparison with a baseline |
| Urgency | 20% | No deadline | Needed next quarter | Fixed decision window this cycle |

**Score** = 8 × fit + 8 × evidence + 4 × urgency. These weights express a management preference. A high score cannot offset a missing approval. This exercise covers discretionary work only. Mandatory work and specialist risk reviews have separate routes.

## Reproduce the comparison

Python 3.10+ with the standard library. Run from the repository root.

```sh
python3 portfolio.py
python3 portfolio.py --weeks 9
python3 portfolio.py --budget 60000
python3 -m unittest -v
```

To test a different assumption, copy [portfolio.csv](portfolio.csv), change A's adoption from `0.75` to `0.60` and run `python3 portfolio.py --file scenario.csv`. C will move into first place.

### What the figures mean

- **Gross capacity value** = annual eligible cases × adoption × net minutes released per case ÷ 60 × hourly rate. Net minutes include human review and rework.
- **Net capacity value** = gross capacity value over 12 months of operation less the full build cost and 12 months of running costs.
- **Break-even adoption** = (build + run costs) ÷ gross capacity value at 100% adoption.
- **Capacity return on investment** = net capacity value ÷ (build + run costs). Cash savings require separate evidence of spend removed.

The model assumes independent proposals, comparable start dates, stable volumes, a shared pool of interchangeable specialist time and productive reuse of released hours. It ignores ramp-up, dependencies and discounting. Compare scenarios before relying on the ranking. The script limits exhaustive comparison to 16 eligible proposals.

---

[Radim Šimánek](https://github.com/Rad1m) · Independent worked example · [Companion release review](https://github.com/Rad1m/responsible-agentic-ai)
