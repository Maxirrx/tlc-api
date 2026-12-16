import pytest

from app.pricing import QuoteError, apply_promo, compute_quote


def test_promo_team_12_yearly():
    q = compute_quote("team", 12, billing="yearly")
    assert apply_promo(q, "").yearly_total == q.yearly_total


def test_promo_team_12_yearly_with_code_LANCEMENT10():
    q = compute_quote("team", 12, billing="yearly")
    assert apply_promo(q, "LANCEMENT10").yearly_total == 810.0


def test_promo_team_12_yearly_with_code_LANCEMENT10_with_space():
    q = compute_quote("team", 12, billing="yearly")
    assert apply_promo(q, " lancement10 ").yearly_total == 810.0


def test_promo_entreprise_25_yearly_with_PARTENAIRE20():
    q = compute_quote("enterprise", 25, billing="yearly")
    assert apply_promo(q, "PARTENAIRE20").yearly_total == 1260.0


def test_promo_team_12_yearly_NOEL50_Error():
    q = compute_quote("team", 12, billing="yearly")
    with pytest.raises(QuoteError):
        apply_promo(q, "NOEL50")


def test_promo_team_12_monthly_LANCEMENT10_Error():
    q = compute_quote("team", 12, billing="monthly")
    with pytest.raises(QuoteError):
        apply_promo(q, "LANCEMENT10")


def test_promo_starter_10_yearly_PARTENAIRE20_Error():
    q = compute_quote("starter", 10, billing="yearly")
    with pytest.raises(QuoteError):
        apply_promo(q, "PARTENAIRE20")


def test_promo_team_3_yearly_LANCEMENT10_Error():
    q = compute_quote("team", 3, billing="yearly")
    with pytest.raises(QuoteError):
        apply_promo(q, "LANCEMENT10")
