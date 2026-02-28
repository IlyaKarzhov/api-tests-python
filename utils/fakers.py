from faker import Faker

fake = Faker()


def random_string(length: int = 8) -> str:
    return fake.pystr(min_chars=length, max_chars=length)


def random_email() -> str:
    return fake.email()


def random_password() -> str:
    return fake.password(length=10, special_chars=True, digits=True, upper_case=True)


def random_float(start: float = 1.0, end: float = 10000.0) -> float:
    return round(fake.pyfloat(min_value=start, max_value=end), 2)


def random_int(start: int = 1, end: int = 100) -> int:
    return fake.random_int(min=start, max=end)
