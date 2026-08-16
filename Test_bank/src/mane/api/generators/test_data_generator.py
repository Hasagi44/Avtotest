import random
from dataclasses import dataclass


@dataclass(frozen=True)
class CreditTestData:
    amount: float
    term_months: int
    expected_debt_balance: float


class TestDataGenerator:
    @staticmethod
    def positive_amount() -> float:
        return float(random.randint(1000, 9000))

    @staticmethod
    def credit_data() -> CreditTestData:
        amount = float(random.randint(5000, 5999))
        return CreditTestData(
            amount=amount,
            term_months=random.choice((6, 12, 24, 36)),
            expected_debt_balance=-amount
        )
