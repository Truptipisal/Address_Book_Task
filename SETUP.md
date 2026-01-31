# 🚀 Address Book API - Setup Instructions

## 📁 Repository Structure
```
Address_Book_Task/
├── main.py              # FastAPI application and routes
├── models.py            # Pydantic data models
├── database.py          # Database operations
├── utils.py             # Utility functions (distance calculation)
├── requirements.txt     # Python dependencies
├── README.md           # Project documentation
└── SETUP.md            # This setup guide
```

## 🔧 Exact Terminal Commands

### Step 1: Clone or Download the Repository
```bash
# Option A: Clone using Git
git clone <repository-url>
cd Address_Book_Task

# Option B: Download and extract ZIP
# Navigate to the extracted folder
cd Address_Book_Task
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
# Method 1: Direct execution
python main.py

# Method 2: Using Uvicorn with auto-reload (recommended for development)
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Method 3: Using Uvicorn on specific port
uvicorn main:app --port 8001
```

### Step 5: Access the Application
- **API Documentation**: http://localhost:8000/docs
- **ReDoc Documentation**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/
- **API Root**: http://localhost:8000/addresses/

## 🧪 Quick Test Commands

### Test Health Check
```bash
curl http://localhost:8000/
```

### Create an Address
```bash
curl -X POST "http://localhost:8000/addresses/" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "John Doe",
       "street": "123 Main St",
       "city": "New York",
       "latitude": 40.7128,
       "longitude": -74.0060
     }'
```

### Get All Addresses
```bash
curl http://localhost:8000/addresses/
```

### Find Nearby Addresses
```bash
curl "http://localhost:8000/addresses/nearby/?latitude=40.7128&longitude=-74.0060&distance_km=10"
```

## 📋 Requirements Verification

### Python Version Check
```bash
python --version
# Should be Python 3.8 or higher
```

### Dependencies Check
```bash
pip list
# Should show: fastapi, uvicorn, pydantic
```

### Database Check
```bash
# After first run, check if database file exists
ls address_book.db
```

## 🛠️ Troubleshooting

### Port Already in Use
```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID)
taskkill /PID <PID> /F

# Or use different port
uvicorn main:app --port 8001
```

### Import Errors
```bash
# Ensure you're in the correct directory
pwd
# Should show path to Address_Book_Task

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Database Issues
```bash
# Delete database file and restart
rm address_book.db
python main.py
```

## 📚 API Endpoints Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/addresses/` | Create new address |
| GET | `/addresses/` | Get all addresses |
| GET | `/addresses/{id}` | Get specific address |
| PUT | `/addresses/{id}` | Update address |
| DELETE | `/addresses/{id}` | Delete address |
| GET | `/addresses/nearby/` | Find nearby addresses |

## 🎯 Success Indicators

✅ Application starts without errors  
✅ Database initializes successfully  
✅ Swagger UI loads at http://localhost:8000/docs  
✅ Can create and retrieve addresses  
✅ Distance calculation works  

## 📝 Assignment Requirements Met

- ✅ **FastAPI minimal API**: Clean, simple REST API
- ✅ **CRUD operations**: Create, read, update, delete addresses
- ✅ **Coordinates**: Address includes latitude/longitude
- ✅ **SQLite database**: Persistent storage with auto-initialization
- ✅ **Validation**: Pydantic models with coordinate validation
- ✅ **Distance queries**: Find addresses within given distance
- ✅ **No GUI required**: Built-in Swagger documentation sufficient
- ✅ **Simple code**: Well-structured, easy to understand
- ✅ **Proper logging**: Comprehensive logging throughout
- ✅ **Best practices**: Modular design, error handling, documentation
