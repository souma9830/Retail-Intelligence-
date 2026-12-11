from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy import String,Float,DateTime,BigInteger
class Base(DeclarativeBase):
    pass

class RetailSale(Base):
    __tablename__ = "retail_sales"
    invoice: Mapped[str] = mapped_column(String, primary_key=True)
    stockcode: Mapped[str] = mapped_column(String, primary_key=True)
    invoicedate: Mapped[str] = mapped_column(DateTime, primary_key=True)
    description: Mapped[str] = mapped_column(String, nullable=False)
    quantity: Mapped[int] = mapped_column(BigInteger, nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    customer_id: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    country: Mapped[str] = mapped_column(String, nullable=False)
    total_amount: Mapped[float] = mapped_column(Float, nullable=False)

  
