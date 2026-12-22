from datetime import date
from decimal import Decimal

from app.database.connection import Base, engine, SessionLocal
from app.database.models import Campaign, Customer, Order


def seed_database():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
        if db.query(Campaign).first():
            print("Database already contains data!")
            return

        campaigns = [
            Campaign(
                name="Summer Sale 2026",
                channel="Google Ads",
                budget=Decimal("5000.00")
            ),
            Campaign(
                name="Black Friday 2026",
                channel="Facebook Ads",
                budget=Decimal("8000.00")
            ),
            Campaign(
                name="Winter Promotion 2026",
                channel="Instagram Ads",
                budget=Decimal("3500.00")
            ),
            Campaign(
                name="New Year Campaign",
                channel="Email Marketing",
                budget=Decimal("2000.00")
            )
        ]

        db.add_all(campaigns)
        db.flush()
        customers = [
            Customer(
                name="John Smith",
                email="john@example.com",
                company="Tech Solutions"
            ),
            Customer(
                name="Emma Wilson",
                email="emma@example.com",
                company="Digital Media"
            ),
            Customer(
                name="Michael Brown",
                email="michael@example.com",
                company="Creative Studio"
            ),
            Customer(
                name="Sophia Davis",
                email="sophia@example.com",
                company="Business Group"
            ),
            Customer(
                name="James Miller",
                email="james@example.com",
                company="Marketing Pro"
            )
        ]

        db.add_all(customers)
        db.flush()

        # Створюємо замовлення
        orders = [
            Order(
                customer_id=customers[0].id,
                campaign_id=campaigns[0].id,
                total_amount=Decimal("1200.00"),
                order_date=date(2026, 11, 2),
                delivery_status="delivered"
            ),
            Order(
                customer_id=customers[1].id,
                campaign_id=campaigns[0].id,
                total_amount=Decimal("850.00"),
                order_date=date(2026, 11, 5),
                delivery_status="delivered"
            ),
            Order(
                customer_id=customers[2].id,
                campaign_id=campaigns[1].id,
                total_amount=Decimal("2400.00"),
                order_date=date(2026, 11, 10),
                delivery_status="delivered"
            ),
            Order(
                customer_id=customers[3].id,
                campaign_id=campaigns[1].id,
                total_amount=Decimal("1750.00"),
                order_date=date(2026, 11, 15),
                delivery_status="in_transit"
            ),
            Order(
                customer_id=customers[4].id,
                campaign_id=campaigns[2].id,
                total_amount=Decimal("950.00"),
                order_date=date(2026, 11, 20),
                delivery_status="pending"
            ),
            Order(
                customer_id=customers[0].id,
                campaign_id=campaigns[3].id,
                total_amount=Decimal("3100.00"),
                order_date=date(2026, 12, 1),
                delivery_status="delivered"
            ),
            Order(
                customer_id=customers[1].id,
                campaign_id=campaigns[2].id,
                total_amount=Decimal("1450.00"),
                order_date=date(2026, 12, 5),
                delivery_status="delivered"
            ),
            Order(
                customer_id=customers[2].id,
                campaign_id=campaigns[3].id,
                total_amount=Decimal("2100.00"),
                order_date=date(2026, 12, 10),
                delivery_status="in_transit"
            ),
            Order(
                customer_id=customers[3].id,
                campaign_id=campaigns[0].id,
                total_amount=Decimal("650.00"),
                order_date=date(2026, 12, 15),
                delivery_status="pending"
            ),
            Order(
                customer_id=customers[4].id,
                campaign_id=campaigns[1].id,
                total_amount=Decimal("2800.00"),
                order_date=date(2026, 12, 20),
                delivery_status="delivered"
            )
        ]

        db.add_all(orders)
        db.commit()

        print("Database created successfully!")
        print("Campaigns:", db.query(Campaign).count())
        print("Customers:", db.query(Customer).count())
        print("Orders:", db.query(Order).count())

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
