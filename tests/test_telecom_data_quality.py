"""
Testes automatizados de Data Quality e integridade do dataset Telecom X Churn.
Garante confiabilidade dos dados antes do treinamento dos modelos preditivos.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pandas as pd

REPO_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = REPO_DIR / "data" / "dados_tratados_telecom.csv"


def _load_df() -> pd.DataFrame:
    assert DATA_FILE.exists(), f"Dataset tratado não encontrado: {DATA_FILE}"
    return pd.read_csv(DATA_FILE)


def test_dataset_schema_and_volume():
    df = _load_df()
    expected_cols = {
        "id_cliente",
        "evasao",
        "meses_contrato",
        "tipo_contrato",
        "gasto_mensal",
        "gasto_total",
    }
    assert expected_cols.issubset(set(df.columns))
    assert len(df) >= 7_000


def test_unique_customer_ids():
    df = _load_df()
    assert df["id_cliente"].isna().sum() == 0
    assert df["id_cliente"].nunique() == len(df)


def test_valid_target_values_and_churn_rate_range():
    df = _load_df()
    valid_target = df["evasao"].dropna()
    assert set(valid_target.unique()).issubset({"Sim", "Nao"})
    churn_rate = (valid_target == "Sim").mean()
    assert 0.15 <= churn_rate <= 0.40


def test_numeric_domains_are_non_negative():
    df = _load_df()
    assert (df["meses_contrato"].dropna() >= 0).all()
    assert (df["gasto_mensal"].dropna() > 0).all()
    assert (df["gasto_total"].dropna() >= 0).all()


def test_financial_consistency_tenure_vs_total_spend():
    df = _load_df()
    active = df[(df["meses_contrato"] >= 2) & df["gasto_total"].notna() & df["gasto_mensal"].notna()]
    assert len(active) > 1_000
    # Gasto acumulado deve superar o gasto mensal em clientes com 2+ meses (tolerância para descontos pontuais)
    consistency_ratio = (active["gasto_total"] >= active["gasto_mensal"]).mean()
    assert consistency_ratio >= 0.99


def test_contract_churn_risk_gradient():
    df = _load_df().dropna(subset=["evasao", "tipo_contrato"])
    rates = df.groupby("tipo_contrato")["evasao"].apply(lambda s: (s == "Sim").mean())
    # Contratos mensais historicamente apresentam maior churn que contratos de longo prazo
    assert rates.max() > rates.min() * 3


def test_notebooks_valid_json_and_no_hardcoded_secrets():
    secret_re = re.compile(r"(AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{36}|sk-[A-Za-z0-9]{20,})")
    notebooks = list(REPO_DIR.rglob("*.ipynb"))
    assert len(notebooks) >= 1
    for nb_path in notebooks:
        raw = nb_path.read_text(encoding="utf-8")
        nb = json.loads(raw)
        assert isinstance(nb.get("cells"), list) and len(nb["cells"]) > 0
        assert not secret_re.search(raw), f"Possível credencial hardcoded em {nb_path.name}"
