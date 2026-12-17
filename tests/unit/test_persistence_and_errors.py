import pytest

from adlc.core.errors import AppError, ConfigurationError


def test_error_hierarchy() -> None:
    assert issubclass(ConfigurationError, AppError)
    with pytest.raises(AppError):
        raise ConfigurationError("bad")
