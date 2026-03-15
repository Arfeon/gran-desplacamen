from __future__ import annotations

from dataclasses import dataclass

from game.domain.model.metric import BoundedMetric


@dataclass(frozen=True, slots=True)
class GovernmentState:
    aprobacion: BoundedMetric
    tension_social: BoundedMetric
    presupuesto: BoundedMetric
    paro_white_collar: BoundedMetric
    paro_blue_collar: BoundedMetric
    legitimidad: BoundedMetric

    @staticmethod
    def initial() -> GovernmentState:
        return GovernmentState(
            aprobacion=BoundedMetric(60.0, 0.0, 100.0),
            tension_social=BoundedMetric(10.0, 0.0, 100.0),
            presupuesto=BoundedMetric(200.0, -500.0, 500.0),
            paro_white_collar=BoundedMetric(5.0, 0.0, 60.0),
            paro_blue_collar=BoundedMetric(10.0, 0.0, 80.0),
            legitimidad=BoundedMetric(70.0, 0.0, 100.0),
        )

    def apply_deltas(self, deltas: dict[str, float]) -> GovernmentState:
        fields = {}
        for field_name in (
            "aprobacion", "tension_social", "presupuesto",
            "paro_white_collar", "paro_blue_collar", "legitimidad",
        ):
            metric: BoundedMetric = getattr(self, field_name)
            delta = deltas.get(field_name, 0.0)
            fields[field_name] = metric.apply_delta(delta)
        return GovernmentState(**fields)
