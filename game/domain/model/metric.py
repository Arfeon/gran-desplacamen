from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class BoundedMetric:
    value: float
    min_val: float
    max_val: float

    def __post_init__(self) -> None:
        clamped = max(self.min_val, min(self.max_val, self.value))
        if clamped != self.value:
            object.__setattr__(self, "value", clamped)

    def apply_delta(self, delta: float) -> BoundedMetric:
        return BoundedMetric(round(self.value + delta, 1), self.min_val, self.max_val)

    def __float__(self) -> float:
        return float(self.value)

    @property
    def ratio(self) -> float:
        span = self.max_val - self.min_val
        if span == 0:
            return 0.0
        return (self.value - self.min_val) / span
