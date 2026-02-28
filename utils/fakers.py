from faker import Faker

from models.advertisements import CreateAdvertisementRequest
from models.auth import RegisterRequest

fake = Faker()


def random_register_request() -> RegisterRequest:
    return RegisterRequest(
        email=fake.email(),
        password=fake.password(length=10, special_chars=True, digits=True, upper_case=True),
        first_name=fake.first_name(),
        last_name=fake.last_name()
    )


def random_advertisement_request() -> CreateAdvertisementRequest:
    return CreateAdvertisementRequest(
        title=fake.pystr(min_chars=5, max_chars=30),
        description=fake.pystr(min_chars=10, max_chars=100),
        price=round(fake.pyfloat(min_value=1.0, max_value=10000.0), 2),
        quantity=fake.random_int(min=1, max=100)
    )
