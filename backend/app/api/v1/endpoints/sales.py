from fastapi import APIRouter, Depends, Query
from sqlalchemy import desc, func, select
from sqlalchemy.orm import Session
from db.database import get_db
from models.sales import RetailSale
from schemas.sales import SalesSummaryResponse, TopProductResponse, CountrySalesResponse, MonthlyTrendResponse
router = APIRouter(prefix="/sales", tags=["Sales Analytics"])


@router.get("/summary", response_model=SalesSummaryResponse)
def get_sales_summary(db: Session = Depends(get_db)):
    stmt = select(
        func.coalesce(func.sum(RetailSale.total_amount),
                      0.0).label("total_revenue"),
        func.count(func.distinct(RetailSale.invoice)).label("total_orders"),
        func.coalesce(func.sum(RetailSale.quantity),
                      0).label("total_units_sold")
    )
    row = db.execute(stmt).one()  # it return exactly one result row
    total_revenue = round(float(row.total_revenue), 2)
    total_orders = int(row.total_orders)
    total_units_sold = int(row.total_units_sold)
    aov = round(float(total_revenue/total_orders),
                2) if total_orders > 0 else 0.0

    return SalesSummaryResponse(
        total_revenue=total_revenue,
        total_order=total_orders,
        total_unit_sold=total_units_sold,
        avg_order_value=aov
    )


@router.get("/top-products", response_model=list[TopProductResponse])
def get_top_products(
        limit: int = Query(default=10, ge=1, le=100),
        db: Session = Depends(get_db),):
    stmt = (
        select(
            RetailSale.stockcode,
            func.max(RetailSale.description).label("description"),
            func.sum(RetailSale.quantity).label("total_quantity"),
            func.sum(RetailSale.total_amount).label("total_revenue"),
        )
        .group_by(RetailSale.stockcode)
        .order_by(desc("total_revenue"))
        .limit(limit)
    )
    rows = db.execute(stmt).all()
    return [
        TopProductResponse(
            stockcode=r.stockcode,
            description=r.description,
            total_quantity=int(r.total_quantity),
            total_revenue=round(float(r.total_revenue), 2),
        )
        for r in rows
    ]


@router.get("/by-country", response_model=list[CountrySalesResponse])
def get_country_sales(db: Session = Depends(get_db)):

    stmt = (
        select(
            RetailSale.country,
            func.count(func.distinct(RetailSale.invoice)
                       ).label("total_orders"),
            func.sum(RetailSale.total_amount).label("total_revenue"),
        )
        .group_by(RetailSale.country)
        .order_by(desc("total_revenue"))
    )

    rows = db.execute(stmt).all()

    return [
        CountrySalesResponse(
            country=r.country,
            total_orders=int(r.total_orders),
            total_revenue=round(float(r.total_revenue), 2),
        )
        for r in rows
    ]


@router.get("/monthly-trend", response_model=list[MonthlyTrendResponse])
def get_monthly_trends(db: Session = Depends(get_db)):
    month_col = func.date_trunc("month", RetailSale.invoicedate).label("month")

    stmt = (
        select(
            month_col,
            func.count(func.distinct(RetailSale.invoice)
                       ).label("total_order"),
            func.coalesce(func.sum(RetailSale.quantity),
                          0).label("total_units_sold"),
            func.coalesce(func.sum(RetailSale.total_amount),
                          0.0).label("total_revenue"),
        ).group_by(month_col)
        .order_by(month_col)
    )

    rows = db.execute(stmt).all()
    return [
        MonthlyTrendResponse(
            month=r.month.strftime("%Y-%m"),
            total_order=int(r.total_order),
            total_units_sold=int(r. total_units_sold),
            total_revenue=round(float(r.total_revenue), 2),
        )
        for r in rows
    ]
