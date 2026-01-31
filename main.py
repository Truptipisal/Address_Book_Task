"""
FastAPI Address Book Application

A simple address book API with SQLite database that supports:
- CRUD operations for addresses
- Coordinate validation
- Distance-based location queries
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query

from models import AddressCreate, AddressUpdate, AddressResponse
from database import init_database, create_address, get_all_addresses, get_address_by_id, update_address, delete_address
from utils import find_nearby_addresses

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle application startup and shutdown."""
    logger.info("Starting FastAPI application...")
    init_database()
    logger.info("Application ready!")
    yield
    logger.info("Shutting down FastAPI application...")


# Initialize FastAPI app
app = FastAPI(
    title="Address Book API",
    description="A simple address book with location-based queries",
    version="1.0.0",
    lifespan=lifespan
)


# Health check endpoint
@app.get("/", tags=["Health"])
async def root():
    """Root endpoint for health check."""
    return {"message": "Address Book API is running", "version": "1.0.0"}


# Create address
@app.post("/addresses/", response_model=AddressResponse, status_code=201)
async def create_new_address(address: AddressCreate):
    """Create a new address entry."""
    try:
        logger.info(f"Creating address for: {address.name}")
        return create_address(address.dict())
    except Exception as e:
        logger.error(f"Error creating address: {e}")
        raise HTTPException(status_code=500, detail="Failed to create address")


# Get all addresses
@app.get("/addresses/", response_model=list[AddressResponse])
async def get_addresses():
    """Retrieve all addresses."""
    try:
        return get_all_addresses()
    except Exception as e:
        logger.error(f"Error getting addresses: {e}")
        raise HTTPException(status_code=500, detail="Failed to retrieve addresses")


# Get specific address
@app.get("/addresses/{address_id}", response_model=AddressResponse)
async def get_address(address_id: int):
    """Retrieve a specific address by ID."""
    try:
        address = get_address_by_id(address_id)
        if not address:
            raise HTTPException(status_code=404, detail="Address not found")
        return address
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting address {address_id}: {e}")
        raise HTTPException(status_code=500, detail="Failed to retrieve address")


# Update address
@app.put("/addresses/{address_id}", response_model=AddressResponse)
async def update_existing_address(address_id: int, address_update: AddressUpdate):
    """Update an existing address."""
    try:
        # Filter out None values
        update_data = {k: v for k, v in address_update.dict().items() if v is not None}
        
        if not update_data:
            raise HTTPException(status_code=400, detail="No valid fields to update")
        
        updated_address = update_address(address_id, update_data)
        if not updated_address:
            raise HTTPException(status_code=404, detail="Address not found")
        
        return updated_address
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating address {address_id}: {e}")
        raise HTTPException(status_code=500, detail="Failed to update address")


# Delete address
@app.delete("/addresses/{address_id}", status_code=204)
async def delete_existing_address(address_id: int):
    """Delete an address by ID."""
    try:
        success = delete_address(address_id)
        if not success:
            raise HTTPException(status_code=404, detail="Address not found")
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting address {address_id}: {e}")
        raise HTTPException(status_code=500, detail="Failed to delete address")


# Find nearby addresses
@app.get("/addresses/nearby/", response_model=list[AddressResponse])
async def get_nearby_addresses(
    latitude: float = Query(..., ge=-90, le=90, description="Latitude of search center"),
    longitude: float = Query(..., ge=-180, le=180, description="Longitude of search center"),
    distance_km: float = Query(..., gt=0, description="Search radius in kilometers")
):
    """Find addresses within a specified distance from given coordinates."""
    try:
        logger.info(f"Searching addresses within {distance_km}km of ({latitude}, {longitude})")
        
        all_addresses = get_all_addresses()
        nearby = find_nearby_addresses(all_addresses, latitude, longitude, distance_km)
        
        return nearby
    except Exception as e:
        logger.error(f"Error finding nearby addresses: {e}")
        raise HTTPException(status_code=500, detail="Failed to find nearby addresses")


if __name__ == "__main__":
    import uvicorn
    logger.info("Starting FastAPI application...")
    uvicorn.run(app, host="0.0.0.0", port=8003)
