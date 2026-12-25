import re
from pydantic import BaseModel, Field, EmailStr, field_validator
from datetime import date

class CustomerRequest(BaseModel):
    customer_name: str = Field(..., min_length=2, max_length=100)
    date_of_birth: date
    email: EmailStr
    mobile_number: str
    address: str = Field(...,
                         min_length=1,
                         max_length=250                        
                         )
    @field_validator("customer_name", "address")
    @classmethod
    def validate_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Field can't be empty")
        return value


    @field_validator("date_of_birth")
    @classmethod
    def validate_dob(cls, value):

        if value >= date.today():
            raise ValueError("Dat of birth must be a past date")

        return value
    
    @field_validator("mobile_number")
    @classmethod
    def validate_mobile(cls, value):
        if not re.fullmatch(r"[6-9][0-9]{9}", value):
            raise ValueError("Invalid phone number")

        return value

class CustomerUpdateRequest(BaseModel):
    email: EmailStr | None = None
    mobile_number: str | None = None
    address: str | None = Field(None,
                         min_length=1,
                         max_length=250
                         )

    @field_validator("mobile_number")
    @classmethod
    def validate_mobile(cls, value):
        if value and not re.fullmatch(r"[6-9][0-9]{9}", value):
            raise ValueError("Invalid phone number")

        return value

class CustomerResponse(BaseModel):
    customer_id: str
    customer_name: str
    email: str
    customer_status: str
    message: str

class CustomerUpdateResponse(BaseModel):
    customer_id: str
    message: str



