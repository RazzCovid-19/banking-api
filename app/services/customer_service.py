from sqlalchemy.orm import Session
from app.models.customer import Customer

from app.repository.customer_repository import CustomerRepository


class CustomerAlreadyExist(Exception):
    pass

class CustomerService:

    @staticmethod
    def create_customer(db: Session, request):

        existing_user = CustomerRepository.find_existing_customer(
            db,
            request.email,
            request.mobile_number
        )


        if existing_user:
            raise CustomerAlreadyExist("Customer with this email or phoe already exist")

        cus_id = CustomerRepository.generate_customer_id(db)

        customer = Customer (
            customer_id = cus_id,
            customer_name=request.customer_name,

            date_of_birth=request.date_of_birth,

            email=str(request.email),

            mobile_number=request.mobile_number,

            address=request.address,

            customer_status="PENDING_KYC",

            kyc_status="PENDING"

        )

        try:
            save_cus = CustomerRepository.save_customer(db, customer)
            return save_cus
        except Exception:
            raise CustomerAlreadyExist("Customer with this email or mobile already exists")

    def getCustomerbyId(db: Session, customerId):
        return CustomerRepository.get_customer(db, customerId)
    
