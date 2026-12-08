import random

class RandomData:
    @staticmethod
    def get_amount(min_value: int = 1, max_value: int = 5000 ) -> float | int:
        return random.randint(min_value, max_value)
    @staticmethod
    def get_mounth(min_value: int = 1, max_value: int = 12) -> int:
        return random.randint(min_value, max_value)
    @staticmethod
    def get_credit_amount(min_value: int = 5000, max_value: int = 15000 ) -> float | int:
        return random.randint(min_value, max_value)