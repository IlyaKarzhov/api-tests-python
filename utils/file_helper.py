from pathlib import Path

TESTDATA_DIR = Path(__file__).parent.parent / "tests" / "testdata"


def get_test_photo_path(filename: str = "test_photo.png") -> Path:
    return TESTDATA_DIR / filename


def to_form_data(payload) -> dict:
    return payload.model_dump(exclude_none=True)
