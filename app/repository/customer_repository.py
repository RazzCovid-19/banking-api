from sqlalchemy.orm import Session
from sqlalchemy import text, select, or_
from app.models.customer import Customer

class CustomerRepository:

    @staticmethod
    def find_existing_customer(db: Session, email, mobile):
        return db.scalars(
            select(Customer)
            .where(
                or_(
                    Customer.email == email,
                    Customer.mobile_number == mobile
                    ))).first()

    
    @staticmethod
    def generate_customer_id(db: Session):
        result = db.execute(
            text(
                "SELECT nextval('payment.customer_id_seq')"
            )
        )

        seq_num = result.scalar_one()

        return f"CUST{seq_num}"


    @staticmethod
    def save_customer(db: Session, customer: Customer):
        try:
            db.add(customer)
            db.commit()
            db.refresh(customer)
            return customer
        except Exception:
            db.rollback()
            raise

    @staticmethod
    def get_customer(db: Session, custoer_id: str) -> Customer | None:
        return db.query(Customer).filter(Customer.customer_id == custoer_id).first()

    @staticmethod
    def update_customer(db: Session, customer: Customer):
        try:
            db.add(customer)
            db.commit()
            db.refresh(customer)
            return customer
        except Exception:
            db.rollback()
            raise

    