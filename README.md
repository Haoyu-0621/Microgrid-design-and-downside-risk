# Microgrid design and downside risk

Code for studying microgrid system configuration and the investor's net present value (NPV) under demand and contract-price downside risks. The case study is a grid-connected microgrid with photovoltaic (PV) generation and battery storage operated under energy management contracting (EMC).

The project considers energy management contracting, in which a third party invests in and operates the microgrid. Electricity supplied to the user is settled at a negotiated fraction of the hourly grid time-of-use (TOU) tariff. The investor bears the cost of grid charging and receives PV export revenue and an agreed share of demand-charge savings.

## Experiments

**System configuration.** Technology selection, installed capacities and hourly dispatch are optimised across demand and contract-price scenarios. The resulting decision space for system configuration contains no investment, PV-only and PV-battery regions. A supplementary sensitivity analysis examines how contractual and economic parameters affect system configuration and investor NPV.

**Downside risks assessment.** The baseline system configuration is held fixed across Latin hypercube sampling (LHS) scenarios and different onset years. Each scenario specifies demand and contract-price factors that remain constant from its onset year to the end of the project. The outputs include lifecycle investor NPV, changes from baseline NPV, cumulative user electricity cost and the empirical median and percentile intervals of scenario NPVs.

The case study concerns an expressway service area in Fuzhou city, southeast part of China. The inputs comprise hourly electricity demand, PV-generation data and the local commercial and industrial TOU tariff schedule.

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

Run `python -m src.run --help` from the repository root for the available commands.

## Input data

The four input workbooks are included in `inputs/`. File names, worksheet names and text labels are in English. Numeric observations and row order are unchanged from the original case-study inputs. Paths and the reference site name are set in `src/config.py`.

| File | Required layout |
|---|---|
| `expressway_service_area_load.xlsx` | `Load` worksheet: `Hour` contains indices 1–8760 and `Load (kW)` gives site demand. |
| `expressway_service_area_pv_output.xlsx` | `PV Output` worksheet: `Hour` contains indices 1–8760 and `PV output (kW)` gives reference PV generation. |
| `pv_reference_capacity.xlsx` | `PV Reference` worksheet: the first column identifies the site and the fifth gives reference PV capacity in kW. `Expressway Service Area` matches `PV_REF_NAME`. |
| `fuzhou_tou_tariff.xlsx` | `TOU Tariff` worksheet: 12 monthly rows, English month names in the first column, and 24 hourly tariffs in CNY/kWh in the following columns. |

Electricity demand, PV output and TOU tariffs must refer to the same hourly sequence for a non-leap year. PV output is normalised by the reference installed capacity.

## Tests

```bash
python -m pytest -q tests -p no:cacheprovider
```

The tests use constructed inputs and mocked solver results. They can run without the original Excel files or a Gurobi licence; they do not reproduce the full optimisation experiments.

## Licence

[MIT](LICENSE).
