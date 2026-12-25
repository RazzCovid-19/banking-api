from fastapi import  Depends, HTTPException, APIRouter
from sqlalchemy.orm import Session
from app.config.database import get_db

from app.schema.customer_schema import (
    CustomerRequest,
    CustomerResponse,
    CustomerUpdateRequest,
    CustomerUpdateResponse
)

from app.services.customer_service import (
    CustomerService,
    CustomerAlreadyExist
)

router = APIRouter(prefix="/api/v1", tags=["Customers"])

@router.post(
    "/customers",
    response_model=CustomerResponse,
    status_code=201
        
)
def create_customer(
        request: CustomerRequest,
        db: Session = Depends(get_db)
):
    try:
        customer = CustomerService.create_customer(
            db,
            request
        )

        return CustomerResponse(
            customer_id=customer.customer_id,

            customer_name=customer.customer_name,

            email=customer.email,

            customer_status=customer.customer_status,

            message="Customer registered successfully"
            
        )
    except CustomerAlreadyExist as error:
        raise HTTPException(
            status_code=409,
            detail={
                "error_code": "CUSTOMER_ALREADY_EXISTS",
                "message": str(error)
            }
        )


@router.get(
    "/customers/{customer_id}",
    response_model=CustomerResponse,
    status_code=200
)
def getCustomerById(
    customer_id: str,
    db: Session = Depends(get_db)
    
):
    customer = CustomerService.getCustomerbyId(db, customer_id)

    if not customer:
        raise HTTPException(
            status_code=404,
            detail={
                "error_code": "CUSTOMER_NOT_FOUND",
                "message": "Customer not found"
            }
        )
    
    return CustomerResponse(
        customer_id=customer.customer_id,

        customer_name=customer.customer_name,

        email=customer.email,

        customer_status=customer.customer_status,

        message="Customer retrieved successfully"
    )

@router.patch(
    "/customers/{customer_id}",
      response_model=CustomerUpdateResponse,
      status_code=201
    )
def updateCustomer(
        customer_id: str,
        request: CustomerUpdateRequest,
        db: Session = Depends(get_db)
):
    customer = CustomerService.updateCustomer(db, customer_id, request)

    if not customer:
        raise HTTPException(
            status_code=404,
            detail={
                "error_code": "CUSTOMER_NOT_FOUND",
                "message": "Customer not found"
            }
        )

    return CustomerUpdateResponse(
        customer_id=customer.customer_id,
        message="Customer updated successfully"
    )
