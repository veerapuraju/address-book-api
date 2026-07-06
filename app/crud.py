from sqlalchemy.orm import Session

from app import models, schemas
from app.logger import logger
from app.utils import calculate_distance


# Create Address
def create_address(db: Session, address: schemas.AddressCreate):
    db_address = models.Address(**address.model_dump())

    db.add(db_address)
    db.commit()
    db.refresh(db_address)

    logger.info(f"New address created with ID: {db_address.id}")

    return db_address


# Get All Addresses
def get_addresses(db: Session):
    return db.query(models.Address).all()


# Get Address By ID
def get_address(db: Session, address_id: int):
    return db.query(models.Address).filter(
        models.Address.id == address_id
    ).first()


# Update Address
def update_address(
        db: Session,
        address_id: int,
        address: schemas.AddressUpdate
):
    db_address = get_address(db, address_id)

    if not db_address:
        logger.warning(f"Address not found with ID: {address_id}")
        return None

    for key, value in address.model_dump().items():
        setattr(db_address, key, value)

    db.commit()
    db.refresh(db_address)

    logger.info(f"Address updated with ID: {address_id}")

    return db_address


# Delete Address
def delete_address(db: Session, address_id: int):
    db_address = get_address(db, address_id)

    if not db_address:
        logger.warning(f"Address not found with ID: {address_id}")
        return None

    db.delete(db_address)
    db.commit()

    logger.info(f"Address deleted with ID: {address_id}")

    return db_address


# Search Addresses within Distance
def search_addresses(
        db: Session,
        latitude: float,
        longitude: float,
        distance: float
):
    logger.info(
        f"Searching addresses near ({latitude}, {longitude}) within {distance} KM"
    )

    addresses = db.query(models.Address).all()

    nearby_addresses = []

    for address in addresses:

        current_distance = calculate_distance(
            latitude,
            longitude,
            address.latitude,
            address.longitude
        )

        if current_distance <= distance:
            nearby_addresses.append(address)

    logger.info(f"Found {len(nearby_addresses)} nearby address(es).")

    return nearby_addresses