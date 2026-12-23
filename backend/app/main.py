
import re

from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.database import Base, engine, get_db
from app.models import Product
from app.products import seed_products
from app.ai_engine import generate_recommendation

app = FastAPI(
    title="SmartCart AI",
    description="AI-Powered Shopping Assistant",
    version="1.0"
)

Base.metadata.create_all(bind=engine)


@app.on_event("startup")
def startup():
    db = next(get_db())
    try:
        seed_products(db)
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Welcome to SmartCart AI!"}


@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).all()


# Product search and filtering
@app.get("/products/search")
def search_products(
    category: str = Query(default=None),
    max_price: float = Query(default=None),
    min_rating: float = Query(default=None),
    db: Session = Depends(get_db)
):
    query = db.query(Product)

    if category:
        query = query.filter(Product.category.ilike(f"%{category}%"))

    if max_price is not None:
        query = query.filter(Product.price <= max_price)

    if min_rating is not None:
        query = query.filter(Product.rating >= min_rating)

    return query.all()


class ChatRequest(BaseModel):
    message: str


@app.post("/chat")
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    message = request.message.lower()

    query = db.query(Product)

    # Detect product category
    if "laptop" in message or "notebook" in message:
        query = query.filter(Product.category.ilike("%laptop%"))
    elif "mobile" in message or "phone" in message or "smartphone" in message:
        query = query.filter(Product.category.ilike("%mobile%"))

    # Detect budget (e.g. under 50000, below 50000)
    budget_match = re.search(
        r"(?:under|below|within|less than|budget of)\s*₹?\s*(\d+(?:,\d{3})*(?:\.\d+)?)",
        message
    )

    if budget_match:
        budget = float(budget_match.group(1).replace(",", ""))
        query = query.filter(Product.price <= budget)

    # Get matching products
    products = query.order_by(Product.price.asc()).all()

    # Generate AI recommendation
    answer = generate_recommendation(request.message, products)

    return {
        "answer": answer,
        "total_results": len(products),
        "products": [
            {
                "id": p.id,
                "name": p.name,
                "brand": p.brand,
                "category": p.category,
                "price": p.price,
                "rating": p.rating,
                "ram": p.ram,
                "storage": p.storage,
                "processor": p.processor
            }
            for p in products
        ]
    }

@app.get("/products/compare")
def compare_products(
    product_id_1: int,
    product_id_2: int,
    db: Session = Depends(get_db)
):
    product1 = db.query(Product).filter(
        Product.id == product_id_1
    ).first()

    product2 = db.query(Product).filter(
        Product.id == product_id_2
    ).first()

    if not product1 or not product2:
        return {"error": "One or both products not found"}

    return {
        "product_1": {
            "name": product1.name,
            "price": product1.price,
            "rating": product1.rating,
            "ram": product1.ram,
            "storage": product1.storage,
            "processor": product1.processor
        },
        "product_2": {
            "name": product2.name,
            "price": product2.price,
            "rating": product2.rating,
            "ram": product2.ram,
            "storage": product2.storage,
            "processor": product2.processor
        },
        "cheaper_product": (
            product1.name
            if product1.price < product2.price
            else product2.name
        ),
        "higher_rated_product": (
            product1.name
            if product1.rating > product2.rating
            else product2.name
        )
    }

