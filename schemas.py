from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class HOAAccountBase(BaseModel):
    account: str
    address: str
    mailing_address: Optional[str] = None
    owner_name: str

class HOAAccountAdmin(HOAAccountBase):
    email: Optional[str] = None
    phone: Optional[str] = None
    flag: Optional[str] = None
    due: Optional[float] = 0.00
    viol_1yr: Optional[int] = 0
    viol_3yrs: Optional[int] = 0
    notes: Optional[int] = None

class HOAAccountMember(HOAAccountBase):
    pass

class SearchQuery(BaseModel):
    account: Optional[str] = None
    address: Optional[str] = None
    mailing_address: Optional[str] = None
    owner_name: Optional[str] = None
