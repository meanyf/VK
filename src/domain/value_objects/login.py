# login.py

from dataclasses import dataclass
import re

@dataclass(frozen=True)
class Login:
    value: str

    _email_regex = re.compile(r"^[^@]+@[^@]+\.[^@]+$")

    def __post_init__(self):
        if not self._email_regex.match(self.value):
            raise ValueError(f"'{self.value}' не является допустимым email адресом")