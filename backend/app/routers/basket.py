"""
SmartBasket AI - Basket Router
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from pydantic import BaseModel
from typing import List, Dict, Optional

router = APIRouter()


class BasketItem(BaseModel):
    """Basket item"""
    product_id: str
    quantity: int = 1
    unit: str = "piece"


class BasketComparisonRequest(BaseModel):
    """Request to compare basket prices"""
    items: List[BasketItem]
    city: Optional[str] = None


class StorePrice(BaseModel):
    """Store price for basket"""
    store_id: str
    store_name: str
    total_price: float
    items: Dict


class BasketComparisonResponse(BaseModel):
    """Basket comparison response"""
    cheapest_store: StorePrice
    all_stores: List[StorePrice]
    total_savings: float
    multi_store_option: Optional[Dict] = None


@router.post("/compare", response_model=BasketComparisonResponse)
async def compare_basket(
    request: BasketComparisonRequest,
    db: Session = Depends(get_db)
):
    """Compare basket prices across stores"""
    
    # TODO: Implement basket comparison logic
    # 1. For each item in the basket
    # 2. Find prices across all stores
    # 3. Calculate total for each store
    # 4. Find cheapest single store
    # 5. Check if multi-store combination is worth it
    
    return {
        "cheapest_store": {
            "store_id": "store1",
            "store_name": "Lidl",
            "total_price": 45.20,
            "items": {}
        },
        "all_stores": [],
        "total_savings": 0,
        "multi_store_option": None
    }


@router.get("/lowest-price/{product_id}")
async def get_lowest_price(
    product_id: str,
    city: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get lowest price for a product"""
    
    # TODO: Implement find lowest price logic
    return {
        "product_id": product_id,
        "cheapest_store": "Lidl",
        "lowest_price": 5.99,
        "original_price": 7.99,
        "discount": 25
    }
