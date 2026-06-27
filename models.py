from sqlalchemy import Column, String, Numeric, Integer, DateTime
from database import Base

class HOAAccountAdmin(Base):
    __tablename__ = "hoa_accounts_admin"
    __table_args__ = {'extend_existing': True}
    
    account = Column(String(50), primary_key=True)
    address = Column(String(255), nullable=False)
    mailing_address = Column(String(255))
    owner_name = Column(String(255), nullable=False)
    email = Column(String(255))
    phone = Column(String(20))
    flag = Column(String(50))
    due = Column(Numeric(10, 2), default=0.00)
    viol_1yr = Column(Integer, default=0)
    viol_3yrs = Column(Integer, default=0)
    notes = Column(Integer)


class HOAAccountMember(Base):
    __tablename__ = "hoa_accounts_mbr"
    __table_args__ = {'extend_existing': True}
    
    account = Column(String(50), primary_key=True)
    address = Column(String(255), nullable=False)
    mailing_address = Column(String(255))
    owner_name = Column(String(255), nullable=False)
