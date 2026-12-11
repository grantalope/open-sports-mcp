# Open-Science Sports Analytics Datasets (CC-BY-4.0)

Every dataset below publishes **aggregated empirical summary statistics** (zero trained model weights, training code, feature-engineering pipelines, API credentials, or personal user data). The six primary catalog datasets are served live in both **CSV** and **JSON** with zero authentication from the [Shark Snip Open Data Catalog](https://sharksnip.com/data-catalog) and indexed via the MCP resource `sharksnip://datasets/public-research`; three additional empirical studies are included below as checked-in CSV snapshots paired with their published articles.

> **Licensing note:** Repository code, examples, and the agent skill in `open-sports-mcp` are licensed under [MIT](../LICENSE). The published aggregated empirical summary datasets below are released under [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) with attribution to Shark Snip Research.

## Live API Downloads (`pandas.read_csv()` / `curl` Ready)

| Dataset | Slug | Live CSV | Live JSON | Checked-In Snapshot | Research Surface |
|---|---|---|---|---|---|
| **Outdoor NFL Wind Physics (Elevated-Wind Residuals)** | `nfl-wind-physics-m4` | [CSV](https://sharksnip.com/api/v1/public/datasets/nfl-wind-physics-m4?format=csv) | [JSON](https://sharksnip.com/api/v1/public/datasets/nfl-wind-physics-m4?format=json) | [`summary_dataset.csv`](nfl-outdoor-wind-physics/summary_dataset.csv) | [NFL Weather Physics](https://sharksnip.com/nfl-weather) |
| **NFL Player Prop Unders Right-Skew (90-Day Audited)** | `nfl-prop-unders-skew-90d` | [CSV](https://sharksnip.com/api/v1/public/datasets/nfl-prop-unders-skew-90d?format=csv) | [JSON](https://sharksnip.com/api/v1/public/datasets/nfl-prop-unders-skew-90d?format=json) | [`summary_dataset.csv`](nfl-player-prop-unders-right-skew/summary_dataset.csv) | [Player Props Fair-Price Studio](https://sharksnip.com/props) |
| **1,030 Sports Betting Myths Tested (Dec 9, 2026 Audit)** | `myth-reactor-1030-summary` | [CSV](https://sharksnip.com/api/v1/public/datasets/myth-reactor-1030-summary?format=csv) | [JSON](https://sharksnip.com/api/v1/public/datasets/myth-reactor-1030-summary?format=json) | — (live API) | [Dec 9 Study](https://sharksnip.com/blog/2026-12-09-we-tested-1030-betting-myths-only-4-beat-vegas) · [Live Myths Lab](https://sharksnip.com/myths) |
| **Dome Teams Outdoors in December Freeze** | `dome-teams-december-freeze` | [CSV](https://sharksnip.com/api/v1/public/datasets/dome-teams-december-freeze?format=csv) | [JSON](https://sharksnip.com/api/v1/public/datasets/dome-teams-december-freeze?format=json) | — (live API) | [Betting Myths Lab](https://sharksnip.com/myths) |
| **Pro Sports Charter Flight & Late-Arrival Fatigue** | `nfl-charter-flight-fatigue` | [CSV](https://sharksnip.com/api/v1/public/datasets/nfl-charter-flight-fatigue?format=csv) | [JSON](https://sharksnip.com/api/v1/public/datasets/nfl-charter-flight-fatigue?format=json) | [`summary_dataset.csv`](nfl-3am-charter-flight-fatigue/summary_dataset.csv) | [124-Team Charter Flight Tracker](https://sharksnip.com/flight-tracker) |
| **NFL Red Zone Efficiency Benchmarks (2024 Team Leaders)** | `red-zone-efficiency-2024` | [CSV](https://sharksnip.com/api/v1/public/datasets/red-zone-efficiency-2024?format=csv) | [JSON](https://sharksnip.com/api/v1/public/datasets/red-zone-efficiency-2024?format=json) | — (live API) | [Sharp Desk Research Center](https://sharksnip.com/blog/research-center) |

### Additional Checked-In Empirical Study Snapshots (CC-BY-4.0)

| Study Folder | Scope & Honest Framing | Checked-In CSV | Full Article |
|---|---|---|---|
| `city-wastewater-flu-sports-performance` | NFL COVID wastewater fade (`n=79`, `q=1.0`, pure myth), NFL/NBA/NHL home-city flu surges (`n=283`/`919`/`552`, coin flip) | [`summary_dataset.csv`](city-wastewater-flu-sports-performance/summary_dataset.csv) | [City Sewage & Flu Games Study](https://sharksnip.com/blog/2026-12-09-we-tracked-city-sewage-to-catch-nfl-flu-games) |
| `kyler-murray-call-of-duty-double-xp` | Kyler Murray Double-XP (`n=7`, sample too tiny), NFL COD launch weeks (`n=364`, `q=1.0`), GTA launch weeks (`n=42`, `q=1.0`) | [`summary_dataset.csv`](kyler-murray-call-of-duty-double-xp/summary_dataset.csv) | [Call of Duty Double-XP Myth Study](https://sharksnip.com/blog/2026-12-09-kyler-murray-call-of-duty-double-xp-myth-tested) |
| `miami-art-basel-vegas-new-orleans-hangover` | New Orleans Overs (`n=235`, priced in), New Orleans home ATS (`n=229`), Miami home ATS (all `217` home games), Las Vegas home ATS (`n=55`), NBA party-city favorites (`n=235`, real margin effect priced in) | [`summary_dataset.csv`](miami-art-basel-vegas-new-orleans-hangover/summary_dataset.csv) | [Nightlife & Party-City Hangover Data](https://sharksnip.com/blog/2026-12-09-new-orleans-vegas-miami-nightlife-hangover-data) |

### Live Rolling Surface Summary CSVs

- **Audited Track Record & CLV Ledger:** `https://sharksnip.com/results/summary.csv` ([live page](https://sharksnip.com/results))
- **Weekly NFL Stadium Weather Summary:** `https://sharksnip.com/nfl-weather/summary.csv` ([live page](https://sharksnip.com/nfl-weather))
- **Tested Betting Myths Summary:** `https://sharksnip.com/myths/summary.csv` ([live page](https://sharksnip.com/myths))
- **Charter Flight Travel Summary:** `https://sharksnip.com/flight-tracker/summary.csv` ([live page](https://sharksnip.com/flight-tracker))

## Reconciliation & Statistical Notes

1. **NFL Player Prop Unders (`nfl-prop-unders-skew-90d`):** Treating the four published market `n` values (`Receptions`, `Receiving Yards`, `Passing TDs`, `Rushing Yards`) as exact hit-rate denominators implies **`555/968` Unders (`57.33%`, `+32.23u`)** vs. **`863/1,720` Overs (`50.17%`, `-126.80u`)**, a **`7.16 pp` gap**. The live API's `4-Market Total` summary row currently reports `57.2%` / `49.7%` (`7.5 pp`) without separate win/loss/push counts published yet. Because individual cards contain same-player and same-game picks, nominal independent two-proportion p-values would be optimistic, so we omit nominal p-values from the checked-in summary CSV and note explicitly that audited card results combine model selection with right-skew yardage physics.
2. **Outdoor NFL Wind Physics (`nfl-wind-physics-m4`):** The `-3.76 pts/SD` closing-total residual and `-1.72 pts/SD` favorite-side closing-spread residual apply specifically in the elevated sustained-wind regime using pregame sustained forecast wind (week-clustered 95% block bootstrap).
3. **Charter Flight Scope (`nfl-3am-charter-flight-fatigue`):** Opponent charter-fatigue top cuts — the **top 25% quartile (`n=1,845`, `-2.9%` ROI)** and **top 10% decile (`n=770`, `-2.4%` ROI)** — show no market edge (pure myth). The separate late-arrival watch split covers **visitors landing after 10 PM destination-local time (`n=34`, `44.1%` ATS)** and remains under sample watch.
4. **1,030 Myths Audit Date (`myth-reactor-1030-summary`):** Snapshot counts (`835` pure myth, `191` real on-field impact priced in, `3` fades, `1` unpriced survivor) reflect the **December 9, 2026** audited snapshot ([dated article](https://sharksnip.com/blog/2026-12-09-we-tested-1030-betting-myths-only-4-beat-vegas)); ongoing tracking lives at [sharksnip.com/myths](https://sharksnip.com/myths).

## Quickstart (Python 3.9+)

```python
import pandas as pd

props = pd.read_csv("https://sharksnip.com/api/v1/public/datasets/nfl-prop-unders-skew-90d?format=csv")
wind = pd.read_csv("https://sharksnip.com/api/v1/public/datasets/nfl-wind-physics-m4?format=csv")
print(props)
print(wind)
```
