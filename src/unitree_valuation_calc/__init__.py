"""2026 Unitree pre-owned residual valuation & rent-vs-buy break-even calculator."""

from .calculator import ValuationResult, estimate_valuation
from .catalog import MODEL_CATALOG, get_model_spec

__all__ = [
    "MODEL_CATALOG",
    "ValuationResult",
    "estimate_valuation",
    "get_model_spec",
]
__version__ = "1.0.0"
