from pydantic import BaseModel

class SupplierInputData(BaseModel):
    retail_sales: float
    retail_transfers: float
    warehouse_sales: float
    recency: int #You can get this by subtracting the suppliers last supply date from the present day -> in days tho 