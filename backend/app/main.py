from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .models import Order, OrderItem, Product
from .schemas import OrderCreate, OrderOut, Product as ProductSchema

app = FastAPI(title="Angular + Python E-commerce API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup() -> None:
    Base.metadata.create_all(bind=engine)
    with Session(engine) as db:
        if db.query(Product).count() == 0:
            db.add_all(
                [
                    Product(
                        name="Wireless Mouse",
                        description="Ergonomic Bluetooth mouse",
                        price=29.99,
                        image_url="https://picsum.photos/seed/mouse/300/200",
                    ),
                    Product(
                        name="Mechanical Keyboard",
                        description="RGB backlit keyboard",
                        price=79.99,
                        image_url="https://picsum.photos/seed/keyboard/300/200",
                    ),
                    Product(
                        name="USB-C Hub",
                        description="7-in-1 hub with HDMI",
                        price=49.99,
                        image_url="https://picsum.photos/seed/hub/300/200",
                    ),
                ]
            )
            db.commit()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/products", response_model=list[ProductSchema])
def list_products(db: Session = Depends(get_db)) -> list[Product]:
    return db.query(Product).order_by(Product.id.asc()).all()


@app.post("/orders", response_model=OrderOut)
def create_order(payload: OrderCreate, db: Session = Depends(get_db)) -> Order:
    if not payload.items:
        raise HTTPException(status_code=400, detail="Order must contain at least one item")

    product_ids = [item.product_id for item in payload.items]
    products = db.query(Product).filter(Product.id.in_(product_ids)).all()
    product_map = {p.id: p for p in products}

    missing = [product_id for product_id in product_ids if product_id not in product_map]
    if missing:
        raise HTTPException(status_code=404, detail=f"Products not found: {missing}")

    order_items = []
    total = 0.0
    for item in payload.items:
        product = product_map[item.product_id]
        line_total = product.price * item.quantity
        total += line_total
        order_items.append(
            OrderItem(product_id=product.id, quantity=item.quantity, price=product.price)
        )

    order = Order(
        customer_name=payload.customer_name,
        customer_email=payload.customer_email,
        total=round(total, 2),
        items=order_items,
    )

    db.add(order)
    db.commit()
    db.refresh(order)
    return order
