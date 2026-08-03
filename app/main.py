from fastapi import FastAPI

from app.database import Base, engine

from app.routers.categories_router import router as category_router
from app.routers.suppliers_router import router as supplier_router
from app.routers.customers_router import router as customer_router
from app.routers.users_router import router as user_router
from app.routers.sales_router import router as sale_router
from app.routers.sale_items_router import router as sale_item_router
from app.routers.payments_router import router as payment_router
from app.routers.receipts_router import router as receipt_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Point of Sale (POS) API",
    version="1.0.0"
)

app.include_router(category_router)
app.include_router(supplier_router)
app.include_router(customer_router)
app.include_router(user_router)
app.include_router(sale_router)
app.include_router(sale_item_router)
app.include_router(payment_router)
app.include_router(receipt_router)