import pytest
from project import Transaction, load_transactions, summarize

def test_transaction_amount():
    t = Transaction("2026-06-27", "Food", "12.50", "Chipotle")
    assert t.amount == 12.50

def test_transaction_str():
    t = Transaction("2026-06-27", "Food", "12.50", "Chipotle")
    assert str(t) == "2026-06-27 | Food | $12.50 | Chipotle"

def test_transaction_category():
    t = Transaction("2026-06-27", "Income", "2500.00", "Paycheck")
    assert t.category == "Income"

def test_invalid_amount():
    with pytest.raises(ValueError):
        t = Transaction("2026-06-27", "Food", "abc", "Chipotle")

def test_load_transactions_returns_list():
    result = load_transactions()
    assert isinstance(result, list)