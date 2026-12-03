"""Basic project settings for the MNQ Market Intelligence starter."""

from dataclasses import dataclass


@dataclass(frozen=True)
class StrategySettings:
    """Initial user-configurable strategy assumptions."""

    instrument: str = "MNQ"
    contracts: int = 2
    dollars_per_point_per_contract: float = 2.0
    minimum_stop_points: float = 50.0
    maximum_stop_points: float = 75.0

    @property
    def dollars_per_point(self) -> float:
        return self.contracts * self.dollars_per_point_per_contract

    def risk_before_costs(self, stop_points: float) -> float:
        """Calculate price risk before commissions and slippage."""
        if stop_points <= 0:
            raise ValueError("Stop distance must be greater than zero.")
        return stop_points * self.dollars_per_point

    def stop_is_within_rules(self, stop_points: float) -> bool:
        return self.minimum_stop_points <= stop_points <= self.maximum_stop_points


STRATEGY = StrategySettings()
