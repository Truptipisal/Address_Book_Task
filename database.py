"""
Database operations for the Address Book application.
"""

import logging
import sqlite3
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

DATABASE_URL = "address_book.db"


def get_db_connection():
    """Create database connection."""
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    """Initialize the SQLite database with addresses table."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS addresses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                street TEXT NOT NULL,
                city TEXT NOT NULL,
                latitude REAL NOT NULL,
                longitude REAL NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        conn.close()
        logger.info("Database initialized successfully")
        
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise


def create_address(address_data: Dict[str, Any]) -> Dict[str, Any]:
    """Create a new address in the database."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO addresses (name, street, city, latitude, longitude)
            VALUES (?, ?, ?, ?, ?)
        """, (address_data['name'], address_data['street'], 
              address_data['city'], address_data['latitude'], address_data['longitude']))
        
        address_id = cursor.lastrowid
        conn.commit()
        
        cursor.execute("SELECT * FROM addresses WHERE id = ?", (address_id,))
        result = cursor.fetchone()
        conn.close()
        
        logger.info(f"Created address with ID: {address_id}")
        return dict(result)
        
    except Exception as e:
        logger.error(f"Failed to create address: {e}")
        raise


def get_all_addresses() -> List[Dict[str, Any]]:
    """Get all addresses from the database."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM addresses ORDER BY created_at DESC")
        results = cursor.fetchall()
        conn.close()
        
        addresses = [dict(row) for row in results]
        logger.info(f"Retrieved {len(addresses)} addresses")
        return addresses
        
    except Exception as e:
        logger.error(f"Failed to get addresses: {e}")
        raise


def get_address_by_id(address_id: int) -> Dict[str, Any] | None:
    """Get a specific address by ID."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM addresses WHERE id = ?", (address_id,))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            logger.info(f"Retrieved address with ID: {address_id}")
            return dict(result)
        else:
            logger.warning(f"Address with ID {address_id} not found")
            return None
            
    except Exception as e:
        logger.error(f"Failed to get address {address_id}: {e}")
        raise


def update_address(address_id: int, update_data: Dict[str, Any]) -> Dict[str, Any] | None:
    """Update an existing address."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Check if address exists
        cursor.execute("SELECT id FROM addresses WHERE id = ?", (address_id,))
        if not cursor.fetchone():
            conn.close()
            return None
        
        # Build update query
        update_fields = []
        update_values = []
        
        for field, value in update_data.items():
            if value is not None:
                update_fields.append(f"{field} = ?")
                update_values.append(value)
        
        if not update_fields:
            conn.close()
            return None
        
        update_fields.append("updated_at = CURRENT_TIMESTAMP")
        update_values.append(address_id)
        
        update_query = f"UPDATE addresses SET {', '.join(update_fields)} WHERE id = ?"
        cursor.execute(update_query, update_values)
        conn.commit()
        
        # Get updated address
        cursor.execute("SELECT * FROM addresses WHERE id = ?", (address_id,))
        result = cursor.fetchone()
        conn.close()
        
        logger.info(f"Updated address with ID: {address_id}")
        return dict(result)
        
    except Exception as e:
        logger.error(f"Failed to update address {address_id}: {e}")
        raise


def delete_address(address_id: int) -> bool:
    """Delete an address by ID."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT id FROM addresses WHERE id = ?", (address_id,))
        if not cursor.fetchone():
            conn.close()
            return False
        
        cursor.execute("DELETE FROM addresses WHERE id = ?", (address_id,))
        conn.commit()
        conn.close()
        
        logger.info(f"Deleted address with ID: {address_id}")
        return True
        
    except Exception as e:
        logger.error(f"Failed to delete address {address_id}: {e}")
        raise
