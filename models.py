"""
Data models for the Address Book application.
"""

from pydantic import BaseModel, Field, field_validator


class AddressBase(BaseModel):
    """Base address model with common fields."""
    name: str = Field(..., min_length=1, max_length=100, description="Full name")
    street: str = Field(..., min_length=1, max_length=200, description="Street address")
    city: str = Field(..., min_length=1, max_length=100, description="City name")
    latitude: float = Field(..., ge=-90, le=90, description="Latitude coordinate (-90 to 90)")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude coordinate (-180 to 180)")
    
    @field_validator('name', 'street', 'city')
    @classmethod
    def validate_non_empty(cls, v):
        """Validate that string fields are not empty or just whitespace."""
        if not v or not v.strip():
            raise ValueError('Field cannot be empty')
        return v.strip()


class AddressCreate(AddressBase):
    """Model for creating new addresses."""
    pass


class AddressUpdate(BaseModel):
    """Model for updating existing addresses."""
    name: str | None = Field(None, min_length=1, max_length=100)
    street: str | None = Field(None, min_length=1, max_length=200)
    city: str | None = Field(None, min_length=1, max_length=100)
    latitude: float | None = Field(None, ge=-90, le=90)
    longitude: float | None = Field(None, ge=-180, le=180)
    
    @field_validator('name', 'street', 'city')
    @classmethod
    def validate_non_empty(cls, v):
        """Validate optional string fields."""
        if v is not None and (not v or not v.strip()):
            raise ValueError('Field cannot be empty when provided')
        return v.strip() if v else v


class AddressResponse(AddressBase):
    """Model for address responses including database fields."""
    id: int
    created_at: str
    updated_at: str
    
    class Config:
        from_attributes = True
