from sqlalchemy import (
    Column,
    BigInteger,
    String,
    Date,
    DateTime,
    func
)

from app.config.database import Base

class Customer(Base):
    __tablename__ = "customers"
    __table_args__ = {"schema" : "payment"}
    id = Column(
        BigInteger,
        primary_key=True,
        index=True
    )

    customer_id = Column(
        String(20),
        unique=True,
        nullable=False
    )

    customer_name = Column(
        String(100),
        nullable=False
    )

    date_of_birth = Column(
        Date,
        nullable=False
    )

    email = Column(
        String(255),
        unique=True,
        nullable=False
    )

    mobile_number = Column(
        String(20),
        unique=True,
        nullable=False
    )

    address = Column(
        String(250),
        nullable=False
    )

    customer_status = Column(
        String(30),
        nullable=False
    )

    kyc_status = Column(
            String(30),
            nullable=False,
            default="PENDING"
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


    
