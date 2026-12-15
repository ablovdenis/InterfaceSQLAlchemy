from pydantic import BaseModel


class Invite(BaseModel):
    boss: str
