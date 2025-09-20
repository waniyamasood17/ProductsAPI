from fastapi import FastAPI, HTTPException, status, Depends
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, validator
from typing import List, Optional
from datetime import datetime
import uuid
import sqlalchemy
from sqlalchemy import create_engine, Column, String, Float, Integer, Boolean, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
import databases
import asyncio

# Database configuration
DATABASE_URL = "sqlite:///./products.db"
database = databases.Database(DATABASE_URL)

# SQLAlchemy setup
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# SQLAlchemy model
class ProductDB(Base):
    __tablename__ = "products"
    
    id = Column(String, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    description = Column(Text, nullable=True)
    price = Column(Float, nullable=False)
    currency = Column(String(3), nullable=False, default="USD")
    category = Column(String(50), nullable=True)
    brand = Column(String(50), nullable=True)
    sku = Column(String(50), nullable=True, unique=True, index=True)
    quantity = Column(Integer, nullable=False, default=0)
    in_stock = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Products API",
    description="A RESTful API for managing product information with SQLite database",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Frontend development server
        "http://127.0.0.1:3000",  # Alternative localhost
        "http://localhost:8080",  # Alternative frontend port
        "http://127.0.0.1:8080",  # Alternative frontend port
        # Add production domains here when deploying
        # "https://yourdomain.com",
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Pydantic models
class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="Product name")
    description: Optional[str] = Field(None, max_length=500, description="Product description")
    price: float = Field(..., gt=0, description="Product price (must be positive)")
    currency: str = Field(default="USD", min_length=3, max_length=3, description="Currency code (ISO 3-letter)")
    category: Optional[str] = Field(None, max_length=50, description="Product category")
    brand: Optional[str] = Field(None, max_length=50, description="Product brand")
    sku: Optional[str] = Field(None, max_length=50, description="Stock Keeping Unit")
    quantity: int = Field(default=0, ge=0, description="Available quantity (must be non-negative)")
    
    @validator('currency')
    def validate_currency(cls, v):
        if v and len(v) != 3:
            raise ValueError('Currency must be a 3-letter ISO code')
        return v.upper() if v else "USD"

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = Field(None, gt=0)
    currency: Optional[str] = Field(None, min_length=3, max_length=3)
    category: Optional[str] = Field(None, max_length=50)
    brand: Optional[str] = Field(None, max_length=50)
    sku: Optional[str] = Field(None, max_length=50)
    quantity: Optional[int] = Field(None, ge=0)
    
    @validator('currency')
    def validate_currency(cls, v):
        if v and len(v) != 3:
            raise ValueError('Currency must be a 3-letter ISO code')
        return v.upper() if v else None

class Product(ProductBase):
    id: str
    in_stock: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Helper functions
def generate_id() -> str:
    """Generate a unique ID for products"""
    return str(uuid.uuid4())

def calculate_in_stock(quantity: int) -> bool:
    """Calculate if product is in stock based on quantity"""
    return quantity > 0

# Database event handlers
@app.on_event("startup")
async def startup():
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()

# API Endpoints

@app.get("/", response_model=dict)
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Welcome to Products API with SQLite Database",
        "version": "2.0.0",
        "database": "SQLite",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.post("/products", response_model=Product, status_code=status.HTTP_201_CREATED)
async def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    """Create a new product"""
    # Check if SKU already exists (if provided)
    if product.sku:
        existing_product = db.query(ProductDB).filter(ProductDB.sku == product.sku).first()
        if existing_product:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Product with SKU '{product.sku}' already exists"
            )
    
    product_id = generate_id()
    now = datetime.utcnow()
    
    db_product = ProductDB(
        id=product_id,
        name=product.name,
        description=product.description,
        price=product.price,
        currency=product.currency,
        category=product.category,
        brand=product.brand,
        sku=product.sku,
        quantity=product.quantity,
        in_stock=calculate_in_stock(product.quantity),
        created_at=now,
        updated_at=now
    )
    
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    
    return db_product

@app.get("/products", response_model=List[Product])
async def get_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Retrieve all products with pagination"""
    products = db.query(ProductDB).offset(skip).limit(limit).all()
    return products

@app.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: str, db: Session = Depends(get_db)):
    """Retrieve a single product by ID"""
    product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID {product_id} not found"
        )
    return product

@app.put("/products/{product_id}", response_model=Product)
async def update_product(product_id: str, product_update: ProductUpdate, db: Session = Depends(get_db)):
    """Update product details"""
    product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID {product_id} not found"
        )
    
    # Check if SKU already exists (if being updated)
    if product_update.sku and product_update.sku != product.sku:
        existing_product = db.query(ProductDB).filter(ProductDB.sku == product_update.sku).first()
        if existing_product:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Product with SKU '{product_update.sku}' already exists"
            )
    
    # Update only provided fields
    update_data = product_update.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(product, field, value)
    
    # Update calculated fields
    product.updated_at = datetime.utcnow()
    product.in_stock = calculate_in_stock(product.quantity)
    
    db.commit()
    db.refresh(product)
    
    return product

@app.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(product_id: str, db: Session = Depends(get_db)):
    """Delete a product by ID"""
    product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID {product_id} not found"
        )
    
    db.delete(product)
    db.commit()
    
    return JSONResponse(status_code=status.HTTP_204_NO_CONTENT, content=None)

# Additional endpoints for database features

@app.get("/products/search/{query}", response_model=List[Product])
async def search_products(query: str, db: Session = Depends(get_db)):
    """Search products by name, description, or category"""
    products = db.query(ProductDB).filter(
        (ProductDB.name.contains(query)) |
        (ProductDB.description.contains(query)) |
        (ProductDB.category.contains(query))
    ).all()
    return products

@app.get("/products/category/{category}", response_model=List[Product])
async def get_products_by_category(category: str, db: Session = Depends(get_db)):
    """Get all products in a specific category"""
    products = db.query(ProductDB).filter(ProductDB.category == category).all()
    return products

@app.get("/products/in-stock", response_model=List[Product])
async def get_products_in_stock(db: Session = Depends(get_db)):
    """Get all products that are currently in stock"""
    products = db.query(ProductDB).filter(ProductDB.in_stock == True).all()
    return products

@app.get("/products/sku/{sku}", response_model=Product)
async def get_product_by_sku(sku: str, db: Session = Depends(get_db)):
    """Get a product by its SKU"""
    product = db.query(ProductDB).filter(ProductDB.sku == sku).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with SKU {sku} not found"
        )
    return product

# Health check endpoint
@app.get("/health", response_model=dict)
async def health_check(db: Session = Depends(get_db)):
    """Health check endpoint with database status"""
    try:
        # Test database connection
        total_products = db.query(ProductDB).count()
        return {
            "status": "healthy",
            "database": "connected",
            "timestamp": datetime.utcnow().isoformat(),
            "total_products": total_products
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "timestamp": datetime.utcnow().isoformat(),
            "error": str(e)
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)