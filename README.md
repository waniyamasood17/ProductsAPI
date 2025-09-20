# Products API - Full Stack Application

A complete, stable full-stack application for managing products with a modern REST API backend and responsive web frontend. This is a production-ready application that is rarely updated.

## 🚀 Features

### Backend API (FastAPI + SQLite)
- ✅ **Complete CRUD Operations** - Create, Read, Update, Delete products
- ✅ **Advanced Search & Filtering** - Search by name, description, category
- ✅ **Data Validation** - Comprehensive input validation with error handling
- ✅ **SQLite Database** - Persistent storage with automatic table creation
- ✅ **CORS Support** - Ready for frontend integration
- ✅ **Auto Documentation** - Interactive Swagger UI and ReDoc
- ✅ **Health Monitoring** - Database health checks and status endpoints

### Frontend Dashboard (HTML + Tailwind CSS + Alpine.js)
- ✅ **Modern UI/UX** - Clean, professional design with Tailwind CSS
- ✅ **Responsive Design** - Works perfectly on desktop, tablet, and mobile
- ✅ **Real-time Search** - Instant search across all product fields
- ✅ **Smart Filtering** - Filter by category and stock status
- ✅ **Interactive Forms** - Modal-based product creation and editing
- ✅ **Toast Notifications** - User feedback for all operations
- ✅ **Loading States** - Visual feedback during API operations

## 📋 Product Data Model

```json
{
  "id": "string (auto-generated UUID)",
  "name": "string (required, 1-100 chars)",
  "description": "string (optional, max 500 chars)",
  "price": "float (required, > 0)",
  "currency": "string (default: USD, 3-letter ISO)",
  "category": "string (optional, max 50 chars)",
  "brand": "string (optional, max 50 chars)",
  "sku": "string (optional, max 50 chars, unique)",
  "quantity": "integer (default: 0, ≥ 0)",
  "in_stock": "boolean (auto-calculated)",
  "created_at": "datetime (auto-generated)",
  "updated_at": "datetime (auto-updated)"
}
```

## 🛠️ Technology Stack

### Backend
- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **SQLite** - Lightweight, serverless database
- **Pydantic** - Data validation using Python type annotations
- **Uvicorn** - ASGI server for production deployment

### Frontend
- **HTML5** - Semantic markup
- **Tailwind CSS** - Utility-first CSS framework
- **Alpine.js** - Lightweight reactive framework
- **Font Awesome** - Icon library
- **Vanilla JavaScript** - No heavy frameworks, pure JS

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ 
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ProductsAPI
   ```

2. **Install backend dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

#### Start the Backend API
```bash
python main.py
```
The API will be available at: http://localhost:8000

#### Start the Frontend (in a new terminal)
```bash
cd frontend
python server.py
```
The frontend will be available at: http://localhost:3000

### Access Points
- **Frontend Dashboard**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **ReDoc Documentation**: http://localhost:8000/redoc

## 📚 API Documentation

### Core Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | API information |
| `GET` | `/health` | Health check with database status |
| `POST` | `/products` | Create a new product |
| `GET` | `/products` | Get all products (with pagination) |
| `GET` | `/products/{id}` | Get a specific product |
| `PUT` | `/products/{id}` | Update a product |
| `DELETE` | `/products/{id}` | Delete a product |

### Advanced Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/products/search/{query}` | Search products by name/description/category |
| `GET` | `/products/category/{category}` | Get products by category |
| `GET` | `/products/in-stock` | Get all in-stock products |
| `GET` | `/products/sku/{sku}` | Get product by SKU |

### Example API Usage

#### Create a Product
```bash
curl -X POST "http://localhost:8000/products" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "MacBook Pro",
    "description": "High-performance laptop for professionals",
    "price": 1999.99,
    "currency": "USD",
    "category": "Electronics",
    "brand": "Apple",
    "sku": "MBP-16-2023",
    "quantity": 10
  }'
```

#### Get All Products
```bash
curl -X GET "http://localhost:8000/products"
```

#### Search Products
```bash
curl -X GET "http://localhost:8000/products/search/laptop"
```

## 🎨 Frontend Features

### Dashboard Overview
- **Product Grid** - Responsive card layout showing all products
- **Search Bar** - Real-time search across name, description, and category
- **Category Filter** - Dropdown to filter by product category
- **Stock Filter** - Filter by in-stock/out-of-stock status
- **Product Counter** - Live count of total products

### Product Management
- **Add Product** - Modal form with all product fields
- **Edit Product** - Pre-filled form for updating existing products
- **Delete Product** - Confirmation dialog for safe deletion
- **View Details** - Complete product information in cards

### User Experience
- **Responsive Design** - Works on all screen sizes
- **Loading States** - Visual feedback during operations
- **Toast Notifications** - Success and error messages
- **Smooth Animations** - Hover effects and transitions
- **Form Validation** - Client-side validation with helpful messages

## 📁 Project Structure

```
ProductsAPI/
├── main.py                 # FastAPI backend application
├── requirements.txt        # Python dependencies
├── products.db            # SQLite database (auto-created)
├── README.md              # This file
├── LICENSE                # MIT License
├── DEPLOYMENT.md          # Deployment guide
├── .gitignore            # Git ignore file
└── frontend/              # Web frontend
    ├── index.html         # Main frontend page
    ├── js/
    │   ├── api.js         # API client for backend communication
    │   └── app.js         # Frontend application logic
    ├── server.py          # Simple HTTP server for frontend
    └── README.md          # Frontend-specific documentation
```

## 🔧 Configuration

### Backend Configuration
- **Database**: SQLite (file: `products.db`)
- **Port**: 8000 (configurable in `main.py`)
- **CORS**: Configured for frontend on port 3000

### Frontend Configuration
- **Port**: 3000 (configurable in `frontend/server.py`)
- **API URL**: http://localhost:8000 (configurable in `frontend/js/api.js`)

## 🚀 Deployment

### Backend Deployment
The FastAPI application can be deployed using:
- **Uvicorn**: `uvicorn main:app --host 0.0.0.0 --port 8000`
- **Docker**: Create a Dockerfile with Python and dependencies
- **Cloud Platforms**: Deploy to Heroku, Railway, DigitalOcean, etc.

### Frontend Deployment
The frontend can be deployed to:
- **Static Hosting**: Netlify, Vercel, GitHub Pages
- **CDN**: Any static file hosting service
- **Web Server**: Nginx, Apache, or any web server

### Production Considerations
1. **Database**: Migrate from SQLite to PostgreSQL/MySQL for production
2. **Authentication**: Add JWT or OAuth authentication
3. **Rate Limiting**: Implement API rate limiting
4. **Caching**: Add Redis for caching frequently accessed data
5. **Monitoring**: Add logging and monitoring tools
6. **HTTPS**: Use SSL certificates for secure communication

## 🧪 Testing

### Manual Testing
1. Start both backend and frontend servers
2. Open http://localhost:3000 in your browser
3. Test all CRUD operations through the UI
4. Verify API endpoints using the Swagger UI at http://localhost:8000/docs

### API Testing
Use the interactive documentation at http://localhost:8000/docs to test all endpoints directly in the browser.

## 🔍 Troubleshooting

### Common Issues

1. **Frontend can't connect to API**
   - Ensure backend is running on port 8000
   - Check CORS configuration in `main.py`
   - Verify API URL in `frontend/js/api.js`

2. **Database errors**
   - Check if `products.db` file exists
   - Ensure SQLite is properly installed
   - Check file permissions

3. **Modal not opening**
   - Check browser console for JavaScript errors
   - Verify Alpine.js is loading correctly
   - Ensure all JavaScript files are accessible

### Getting Help
1. Check the browser console for error messages
2. Verify both servers are running and accessible
3. Test API endpoints directly using curl or Swagger UI
4. Review the deployment guide in `DEPLOYMENT.md`

## 📈 Project Status

**This is a stable, production-ready application that is rarely updated.** The current feature set is complete and sufficient for most product management needs.

### Current Capabilities
- ✅ Complete CRUD operations for products
- ✅ Advanced search and filtering
- ✅ Responsive web interface
- ✅ SQLite database with persistence
- ✅ RESTful API with auto-documentation
- ✅ CORS support for frontend integration

### Maintenance Policy
- **Bug fixes**: Will be addressed if critical issues are reported
- **Security updates**: Will be applied as needed
- **Feature requests**: Generally not accepted - this is a complete, stable application
- **Dependencies**: Will be updated only for security reasons

If you need additional features, consider forking the repository and implementing them yourself.

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

**This project is stable and rarely updated.** 

- **Bug fixes**: Pull requests for critical bugs are welcome
- **Security issues**: Please report security vulnerabilities privately
- **Feature requests**: Generally not accepted - this is a complete application
- **Documentation**: Improvements to documentation are welcome

If you need additional features, consider forking the repository and implementing them yourself.

## 📞 Support

**Limited support available** - This is a stable, rarely-updated project.

If you encounter issues:
1. Check the troubleshooting section above
2. Review the API documentation at http://localhost:8000/docs
3. For critical bugs only, open an issue on the project repository

**Note**: This project is considered complete and stable. Support is limited to critical issues only.

---

**Built with ❤️ using FastAPI, SQLite, HTML, Tailwind CSS, and Alpine.js**