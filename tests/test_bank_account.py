import pytest

from app.bank_account import BankAccount


@pytest.fixture
def account_with_100():
    return BankAccount("Jan", 100)


def test_create_account_with_default_balance():
    # Arrange & Act
    account = BankAccount("Jan")

    # Assert
    assert account.balance == 0.0


def test_create_account_with_initial_balance():
    # Arrange & Act
    account = BankAccount("Jan", 100)

    # Assert
    assert account.balance == 100


def test_create_account_with_negative_balance_raises():
    # Arrange, Act & Assert
    with pytest.raises(
        ValueError,
        match="Saldo początkowe nie może być ujemne",
    ):
        BankAccount("Jan", -10)


@pytest.mark.parametrize("amount, expected_balance", [(50, 150), (25, 125)])
def test_deposit_increases_balance(account_with_100, amount, expected_balance):
    # Act
    account_with_100.deposit(amount)

    # Assert
    assert account_with_100.balance == expected_balance


def test_deposit_negative_amount_raises(account_with_100):
    # Act & Assert
    with pytest.raises(ValueError, match="Kwota wpłaty musi być dodatnia"):
        account_with_100.deposit(-10)


def test_deposit_zero_raises(account_with_100):
    # Act & Assert
    with pytest.raises(ValueError, match="Kwota wpłaty musi być dodatnia"):
        account_with_100.deposit(0)


def test_withdraw_decreases_balance(account_with_100):
    # Act
    account_with_100.withdraw(30)

    # Assert
    assert account_with_100.balance == 70


def test_withdraw_more_than_balance_raises(account_with_100):
    # Act & Assert
    with pytest.raises(ValueError, match="Brak wystarczających środków"):
        account_with_100.withdraw(200)


def test_withdraw_negative_amount_raises(account_with_100):
    # Act & Assert
    with pytest.raises(ValueError, match="Kwota wypłaty musi być dodatnia"):
        account_with_100.withdraw(-10)


def test_transfer_moves_money_between_accounts():
    # Arrange
    account_a = BankAccount("A", 100)
    account_b = BankAccount("B", 0)

    # Act
    account_a.transfer(account_b, 50)

    # Assert
    assert account_a.balance == 50
    assert account_b.balance == 50


def test_repr_returns_expected_text(account_with_100):
    # Act
    result = repr(account_with_100)

    # Assert
    assert result == "BankAccount(owner='Jan', balance=100)"
