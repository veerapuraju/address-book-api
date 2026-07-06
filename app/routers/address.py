'''
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud, schemas

router = APIRouter(
    prefix="/addresses",
    tags=["Addresses"]
)


@router.post("/", response_model=schemas.AddressResponse)
def create_address(address: schemas.AddressCreate, db: Session = Depends(get_db)):
    return crud.create_address(db, address)


@router.get("/", response_model=list[schemas.AddressResponse])
def get_addresses(db: Session = Depends(get_db)):
    return crud.get_addresses(db)


@router.get("/{address_id}", response_model=schemas.AddressResponse)
def get_address(address_id: int, db: Session = Depends(get_db)):
    address = crud.get_address(db, address_id)

    if not address:
        raise HTTPException(status_code=404, detail="Address not found")

    return address


@router.put("/{address_id}", response_model=schemas.AddressResponse)
def update_address(address_id: int,
                   address: schemas.AddressUpdate,
                   db: Session = Depends(get_db)):

    updated = crud.update_address(db, address_id, address)

    if not updated:
        raise HTTPException(status_code=404, detail="Address not found")

    return updated


@router.delete("/{address_id}")
def delete_address(address_id: int, db: Session = Depends(get_db)):

    deleted = crud.delete_address(db, address_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Address not found")

    return {"message": "Address deleted successfully"}


@router.get("/search/", response_model=list[schemas.AddressResponse])
def search_addresses(
    latitude: float,
    longitude: float,
    distance: float,
    db: Session = Depends(get_db)
):
    return crud.search_addresses(
        db,
        latitude,
        longitude,
        distance
    )
'''

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud, schemas

router = APIRouter(
    prefix="/addresses",
    tags=["Addresses"]
)


# Create Address
@router.post("/", response_model=schemas.AddressResponse)
def create_address(
        address: schemas.AddressCreate,
        db: Session = Depends(get_db)
):
    return crud.create_address(db, address)


# Get All Addresses
@router.get("/", response_model=list[schemas.AddressResponse])
def get_addresses(
        db: Session = Depends(get_db)
):
    return crud.get_addresses(db)


# Search Addresses by Distance
@router.get("/search/", response_model=list[schemas.AddressResponse])
def search_addresses(
        latitude: float,
        longitude: float,
        distance: float,
        db: Session = Depends(get_db)
):
    return crud.search_addresses(
        db=db,
        latitude=latitude,
        longitude=longitude,
        distance=distance
    )


# Get Address by ID
@router.get("/{address_id}", response_model=schemas.AddressResponse)
def get_address(
        address_id: int,
        db: Session = Depends(get_db)
):
    address = crud.get_address(db, address_id)

    if address is None:
        raise HTTPException(
            status_code=404,
            detail="Address not found"
        )

    return address


# Update Address
@router.put("/{address_id}", response_model=schemas.AddressResponse)
def update_address(
        address_id: int,
        address: schemas.AddressUpdate,
        db: Session = Depends(get_db)
):
    updated_address = crud.update_address(
        db,
        address_id,
        address
    )

    if updated_address is None:
        raise HTTPException(
            status_code=404,
            detail="Address not found"
        )

    return updated_address


# Delete Address
@router.delete("/{address_id}")
def delete_address(
        address_id: int,
        db: Session = Depends(get_db)
):
    deleted_address = crud.delete_address(
        db,
        address_id
    )

    if deleted_address is None:
        raise HTTPException(
            status_code=404,
            detail="Address not found"
        )

    return {
        "message": "Address deleted successfully"
    }