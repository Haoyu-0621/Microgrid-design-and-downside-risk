"""Model inputs, physical constraints and experiment settings."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Input workbooks
INPUT_DIR = ROOT / "inputs"
RAW_LOAD_FILE = INPUT_DIR / "expressway_service_area_load.xlsx"
PV_PROFILE_FILE = INPUT_DIR / "expressway_service_area_pv_output.xlsx"
PV_REF_FILE = INPUT_DIR / "pv_reference_capacity.xlsx"
PV_REF_NAME = "Expressway Service Area"
TOU_FILE = INPUT_DIR / "fuzhou_tou_tariff.xlsx"
N = 8760
MONTH_DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

# Capacity and operating limits
PV_MIN = 0.0  # kW
PV_MAX = 3000.0  # kW
ESS_MIN = 0.0  # kWh
ESS_MAX = 2000.0  # kWh
ESS_ENTRY_POWER_KW = 0.0  # Minimum battery power when installed, kW
C_RATE = 0.5  # Battery power / energy capacity, 1/h
SOC_LO, SOC_HI = 0.05, 0.95
ROUNDTRIP = 0.90
DEGRADE = 0.022  # Annual battery capacity degradation fraction
PV_DEGRADE = 0.005  # Annual PV output degradation fraction
MIN_SELF_USE = 0.70  # PV self-use requirement for planning and normal operation
EXPORT_MAX_KW = 1000.0  # Export-power limit for planning and all fixed-capacity states
PV_MIN_ENTRY_KW = 200.0  # Minimum installed PV capacity, kW
ESS_MIN_ENTRY_KWH = 100.0  # Minimum installed battery energy capacity, kWh
ALLOW_ESS_ONLY = False

# Investment, operating costs and settlement
PV_CAPEX = 3800.0  # CNY/kW
ESS_CAPEX = 1000.0  # CNY/kWh
FIXED_ENG = 0.0  # Fixed project cost, CNY
PV_OM = 40.0  # CNY/kW/year
ESS_OM_RATE = 0.02  # Annual O&M / battery investment
VAR_OM = 0.0
DEMAND_CHARGE = 40.0  # CNY/kW/month
DEMAND_PEAK = 1.15  # Billing-demand margin
DEMAND_SHARE = 0.2  # Investor's share of demand-charge savings
BASELINE_GAMMA = 0.80  # Contract electricity price / grid TOU tariff
SELL_DISCOUNT = BASELINE_GAMMA
EXPORT_PRICE = 0.35  # CNY/kWh
R_REQ = 0.05  # Annual discount rate
SALVAGE = 0.05  # Residual value / initial investment
LIFE = 15  # Years
ESS_FEE_KWH = 0.0
PRICING_RULE_TOU_SERVICE = "tou_storage_service"
PRICING_RULE = PRICING_RULE_TOU_SERVICE
ARBITRAGE_SHARE = 0.0

# Solver settings
THREADS = 4
VERBOSE = 0
TIME_LIMIT = 600.0  # Seconds per solve
MUTEX_FORMULATION = "binary"  # "binary", "sos" or "indicator"
MIP_GAP = 1e-3
MIP_GAP_ABS = 1000.0  # CNY
METHOD = 1
TOU_MIP_FOCUS = 1
TOU_METHOD = 0
TOU_LP_WARM_START = False


def gamma_floor(base_sell: float) -> float:
    """Contract-price factor at which the reference sale price equals the export tariff."""
    if base_sell <= 0:
        raise ValueError("基准售价必须为正数")
    return EXPORT_PRICE / base_sell


def sell_price(gamma: float, base_sell: float) -> float:
    """Electricity settlement price, without a price floor."""
    return gamma * base_sell


def invest_of(pv_kw: float, ess_kwh: float) -> float:
    return FIXED_ENG + PV_CAPEX * pv_kw + ESS_CAPEX * ess_kwh


# Experiment outputs and scenario design
OUTPUT_ROOT = ROOT / "codex工作文件" / "实验结果"
LHS_N = 1000
LHS_SEED = 20260913
LHS_ALPHA_BOUNDS = (0.25, 1.0)
LHS_GAMMA_BOUNDS = (0.40, 1.0)
BASELINE_OUTPUT = OUTPUT_ROOT / "pv_priority_baseline"
LHS_OUTPUT = OUTPUT_ROOT / "locked_lhs_export_cap_1000_gamma1"
SENSITIVITY_OUTPUT = OUTPUT_ROOT / "sensitivity_reoptimized_with_fit"
SENSITIVITY_BINARY_CASES = ("demand_share_15pct", "discount_rate_6pct")
