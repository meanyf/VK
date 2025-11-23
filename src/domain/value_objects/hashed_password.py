# hashed_password.py

from dataclasses import dataclass
from typing import Self
import bcrypt

@dataclass(frozen=True)
class HashedPassword:
    value: str

    @classmethod
    def from_plain(cls, plain: str) -> Self:
        hash_value = bcrypt.hashpw(plain.encode(), bcrypt.gensalt())
        return cls(hash_value.decode())

    def verify(self, plain: str) -> bool:
        return bcrypt.checkpw(plain.encode(), self.value.encode())
