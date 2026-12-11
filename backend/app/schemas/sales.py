from pydantic import BaseModel

class SalesSummary(BaseModel):
    total_revenue:float
    total_order:int
    total_unit_sold:int
    avg_order_value:float

class TopProduct(BaseModel):
    stockcode:str
    description:str
    total_quantity:int
    total_revenue:float

class CountrySalesReport(BaseModel):
    country:str
    total_orders:int
    total_revenue:float


class MonthlyTrendResponse(BaseModel):
    month:str
    total_order:int
    total_units_sold:int
    total_revenue:float

class InventoryAlertResponse(BaseModel):
    stockcode:str
    description:str
    avg_daily_demand:float
    safety_stock:int
    reorder_point:float
    need_reorder:bool
    lead_time_days:int

SalesSummaryResponse = SalesSummary
TopProductResponse = TopProduct
CountrySalesResponse = CountrySalesReport
InventoryAlertResponse=InventoryAlertResponse
MonthlyTrendResponse=MonthlyTrendResponse


