import pytest

from config.settings import STRATEGY, StrategySettings


def test_two_contract_risk_examples():
    assert STRATEGY.risk_before_costs(50) == 200
    assert STRATEGY.risk_before_costs(60) == 240
    assert STRATEGY.risk_before_costs(75) == 300


def test_stop_range_boundaries():
    assert STRATEGY.stop_is_within_rules(50)
    assert STRATEGY.stop_is_within_rules(75)
    assert not STRATEGY.stop_is_within_rules(49)
    assert not STRATEGY.stop_is_within_rules(76)


def test_zero_or_negative_stop_is_rejected():
    with pytest.raises(ValueError):
        STRATEGY.risk_before_costs(0)
    with pytest.raises(ValueError):
        STRATEGY.risk_before_costs(-1)


def test_position_value_uses_contract_count():
    assert StrategySettings(contracts=2).dollars_per_point == 4
