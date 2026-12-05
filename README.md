# Microgrid design and downside risk

Code for studying microgrid system configuration and the investor's net present value (NPV) under demand and contract-price downside risks. The case study is a grid-connected microgrid with photovoltaic (PV) generation and battery storage operated under energy management contracting (EMC).

The project considers energy management contracting, in which a third party invests in and operates the microgrid. Electricity supplied to the user is settled at a negotiated fraction of the hourly grid time-of-use (TOU) tariff. The investor bears the cost of grid charging and receives PV export revenue and an agreed share of demand-charge savings.

## Experiments

**System configuration.** Technology selection, installed capacities and hourly dispatch are optimised across demand and contract-price scenarios. The resulting decision space for system configuration contains no investment, PV-only and PV-battery regions. A supplementary sensitivity analysis reoptimises capacities under 19 parameter settings.

**Downside risks assessment.** The baseline capacities are held fixed across 1,000 Latin hypercube sampling (LHS) scenarios and 15 onset years. Each scenario specifies demand and contract-price factors that remain constant from its onset year to the end of the project. The outputs include lifecycle investor NPV, changes from baseline NPV, cumulative user electricity cost and the empirical median and percentile intervals of scenario NPVs.

The case study uses hourly electricity demand and PV-generation data from the Luoyuan expressway service area in Fujian, China, together with the local time-of-use tariff.

## Repository structure

```text
src/
  config.py        Model parameters and file paths
  data.py          Input processing and result storage
  model.py         System configuration, hourly dispatch and contractual accounting
  experiment1.py   System configuration, decision space and sensitivity
  experiment2.py   LHS scenarios and fixed-capacity downside risks assessment
  plots.py         Figures generated from saved results
  run.py           Command-line entry point
tests/             Unit and workflow tests
```

## Installation

Python 3.10 or later and a valid Gurobi licence are required for optimisation. From the cloned repository directory, install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Input data

The four input workbooks are included in `inputs/`. File names, worksheet names and text labels are in English. Numeric observations and row order are unchanged from the original case-study inputs. Paths and the reference site name are set in `src/config.py`.

| File | Required layout |
|---|---|
| `luoyuan_load.xlsx` | `Load` worksheet: `Hour` contains indices 1–8760 and `Load (kW)` gives site demand. |
| `luoyuan_pv_output.xlsx` | `PV Output` worksheet: `Hour` contains indices 1–8760 and `PV output (kW)` gives reference PV generation. |
| `pv_reference_capacity.xlsx` | `PV Reference` worksheet: the first column identifies the site and the fifth gives reference PV capacity in kW. `Luoyuan Service Area` matches `PV_REF_NAME`. |
| `fuzhou_tou_tariff.xlsx` | `TOU Tariff` worksheet: 12 monthly rows, English month names in the first column, and 24 hourly tariffs in CNY/kWh in the following columns. |

Electricity demand, PV output and TOU tariffs must refer to the same hourly sequence for a non-leap year. PV output is normalised by the reference installed capacity.

## Running the analysis

Run commands from the repository root:

```bash
# Baseline system configuration and hourly dispatch
python -m src.run baseline

# Decision space for system configuration
python -m src.run experiment1

# Fixed-capacity downside risks assessment across onset years
python -m src.run experiment2

# One-at-a-time parameter sensitivity with capacity reoptimisation
python -m src.run sensitivity

# Figures from saved results; no optimisation is performed
python -m src.run plot
```

To generate the scenario set without solving the model:

```bash
python -m src.run experiment2 --prepare-only
```

Results are saved under `codex工作文件/实验结果/` by default. Calculation commands accept `--out`; the plotting command accepts `--root` for the result root and `--out` for figures. Run `python -m src.run --help` or add `--help` to a subcommand for details. Decision-space calculations and scenario evaluations support resuming interrupted runs.

## Model settings

The baseline demand factor is 1.0 and the contract-price factor is 0.8. The project horizon is 15 years. The main scenario set independently samples demand factors from 0.25–1.0 and contract-price factors from 0.4–1.0, using seed `20260913`. Values above 0.8 provide higher-price comparisons. The equally weighted scenarios describe variability in financial outcomes within the sampled scenario set, rather than empirically estimated event probabilities.

System configuration, decision-space calculations and all fixed-capacity operating states use the same 1,000 kW export-power limit, set by `EXPORT_MAX_KW`. This limit also applies to exports reconstructed for subsequent operating years. System configuration and baseline operation impose a 70% PV self-consumption requirement; operation under demand and contract-price scenarios releases that requirement. PV and battery calendar degradation remain indexed to project commissioning when cash flows are assembled across onset years.

Charging-discharging exclusivity is a mandatory constraint in baseline system configuration, decision-space calculations, parameter sensitivity and downside risks assessment. Binary, SOS1 and indicator formulations express the same exclusivity requirement; there is no option to disable it. Figures are handled separately in `plots.py` and read saved results with matching constraint settings. Cached results and checkpoints are checked against the current model and input data before reuse.

## Tests

```bash
python -m pytest -q tests -p no:cacheprovider
```

The tests use constructed inputs and mocked solver results. They can run without the original Excel files or a Gurobi licence; they do not reproduce the full optimisation experiments.

## Licence

[MIT](LICENSE).
