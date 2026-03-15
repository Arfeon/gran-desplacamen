from __future__ import annotations

from dataclasses import dataclass

from game.domain.model.metric import BoundedMetric


@dataclass(frozen=True, slots=True)
class CorporationState:
    valor_accion: BoundedMetric
    cash: BoundedMetric
    imagen: BoundedMetric
    nivel_tech: BoundedMetric
    riesgo_regulatorio: BoundedMetric
    moral_interna: BoundedMetric

    @staticmethod
    def initial() -> CorporationState:
        return CorporationState(
            valor_accion=BoundedMetric(100.0, 0.0, 500.0),
            cash=BoundedMetric(150.0, -100.0, 500.0),
            imagen=BoundedMetric(60.0, 0.0, 100.0),
            nivel_tech=BoundedMetric(2.0, 0.0, 10.0),
            riesgo_regulatorio=BoundedMetric(10.0, 0.0, 100.0),
            moral_interna=BoundedMetric(70.0, 0.0, 100.0),
        )

    def apply_deltas(self, deltas: dict[str, float]) -> CorporationState:
        fields = {}
        for field_name in (
            "valor_accion", "cash", "imagen",
            "nivel_tech", "riesgo_regulatorio", "moral_interna",
        ):
            metric: BoundedMetric = getattr(self, field_name)
            delta = deltas.get(field_name, 0.0)
            fields[field_name] = metric.apply_delta(delta)
        return CorporationState(**fields)
