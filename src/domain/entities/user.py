# user.py

from dataclasses import dataclass, field, replace
from datetime import datetime
from src.domain.value_objects.login import Login
from src.domain.value_objects.hashed_password import HashedPassword
from typing import Literal, Self
import uuid

Env = Literal["prod", "preprod", "stage"]
Domain = Literal["canary", "regular"]

@dataclass(frozen=True)
class User:
    created_at: datetime
    login: Login
    password_hash: HashedPassword
    env: Env
    domain: Domain

    id: uuid.UUID = field(default_factory=uuid.uuid4)
    project_id: uuid.UUID | None = None
    locktime: datetime | None = None

    def with_locktime(self, new_locktime: datetime | None):
        return replace(self, locktime=new_locktime)
    
    def unlock(self):
        return self.with_locktime(None)

    @classmethod
    def create(
        cls,
        login: Login,
        password_hash: HashedPassword,
        env: Env,
        domain: Domain,
        *,
        id: uuid.UUID | None = None,
        project_id: uuid.UUID | None = None,
        created_at: datetime | None = None,
    ) -> Self:
        return cls(
            created_at=created_at or datetime.now(),
            login=login,
            password_hash=password_hash,
            env=env,
            domain=domain,
            id=id or uuid.uuid4(),
            project_id=project_id,
            locktime=None,
        )
  