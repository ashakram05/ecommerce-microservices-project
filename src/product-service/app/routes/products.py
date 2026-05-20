from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, status

from app.models.product import Product
from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate
from app.storage import products_by_id


router = APIRouter()


@router.post("", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductCreate) -> Product:
    product = Product(**payload.model_dump())
    products_by_id[product.id] = product
    return product


@router.get("", response_model=list[ProductResponse])
def get_products() -> list[Product]:
    return list(products_by_id.values())


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: str) -> Product:
    product = products_by_id.get(product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found.")
    return product


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: str, payload: ProductUpdate) -> Product:
    product = products_by_id.get(product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found.")

    updated_data = payload.model_dump(exclude_unset=True)
    updated_product = product.model_copy(
        update={**updated_data, "updated_at": datetime.now(timezone.utc)}
    )
    products_by_id[product_id] = updated_product
    return updated_product


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: str) -> None:
    if product_id not in products_by_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found.")
    del products_by_id[product_id]
