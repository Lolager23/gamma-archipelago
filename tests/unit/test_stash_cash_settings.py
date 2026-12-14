"""Cash per AP stash is seed-bound, exported and independent of loot/count settings."""

import pytest

from gamma_archipelago.configuration import (
    ConfigurationError,
    build_configuration,
    defaults,
    encode_configuration,
)
from gamma_archipelago.web_planner import metadata, player_document, preview


@pytest.mark.parametrize("amount", [0, 12345, 1000000])
def test_stash_cash_exports_binds_and_does_not_change_reward_slots(amount):
    values = defaults() | {"rewards_loot_stashes": 1, "stash_cash_rubles": amount}
    configuration = build_configuration(values)
    assert configuration.option("stash_cash_rubles") == amount
    assert configuration.digest != build_configuration(values | {"stash_cash_rubles": 5000}).digest
    assert f"option|stash_cash_rubles|{amount}" in encode_configuration("a" * 64, configuration)
    assert (
        player_document("CashTest", values)["S.T.A.L.K.E.R. GAMMA"]["stash_cash_rubles"] == amount
    )
    result, baseline = preview(values, {}), preview(values | {"stash_cash_rubles": 5000}, {})
    assert result["pool_budget"] == baseline["pool_budget"]
    assert result["checks"] == baseline["checks"]
    assert result["rewards"] == baseline["rewards"]


def test_omitted_stash_cash_preserves_original_digest_and_wire_format():
    values = defaults()
    legacy = {key: value for key, value in values.items() if key != "stash_cash_rubles"}
    original, explicit = build_configuration(legacy), build_configuration(values)
    assert original.digest == explicit.digest
    assert original.option("stash_cash_rubles") == 5000
    assert "option|stash_cash_rubles|" not in encode_configuration("a" * 64, explicit)
    control = next(row for row in metadata()["advanced"] if row["key"] == "stash_cash_rubles")
    assert control["label"] == "Cash per AP stash (RU)" and control["maximum"] == 1000000


@pytest.mark.parametrize("amount", [-1, 1000001, True, None, 1.5, "5000"])
def test_invalid_stash_cash_is_rejected(amount):
    with pytest.raises(ConfigurationError, match="stash_cash_rubles"):
        build_configuration(defaults() | {"stash_cash_rubles": amount})
