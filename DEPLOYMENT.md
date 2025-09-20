# Deployment Guide

This guide covers different deployment options for the Products API application.

## 🚀 Quick Deployment Options

### 1. Local Development
```bash
# Backend
python main.py

# Frontend (new terminal)
cd frontend
python server.py
```

### 2. Production with Uvicorn
```bash
# Backend
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4

# Frontend (serve static files with nginx/apache)
```

## ☁️ Cloud Deployment

### Heroku
1. Create `Procfile`:
   ```
   web: uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

2. Deploy:
   ```bash
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
   ```

### Railway
1. Connect your GitHub repository
2. Railway will auto-detect Python and install dependencies
3. Set environment variables if needed

### DigitalOcean App Platform
1. Connect GitHub repository
2. Configure build settings:
   - Build command: `pip install -r requirements.txt`
   - Run command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

## 🐳 Docker Deployment

### Backend Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Frontend Dockerfile
```dockerfile
FROM nginx:alpine

COPY frontend/ /usr/share/nginx/html/

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
```

### Docker Compose
```yaml
version: '3.8'
services:
  backend:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=sqlite:///./products.db
  
  frontend:
    build: ./frontend
    ports:
      - "3000:80"
    depends_on:
      - backend
```

## 🔧 Production Configuration

### Environment Variables
```bash
# Database
DATABASE_URL=postgresql://user:password@localhost/products

# Security
SECRET_KEY=your-secret-key-here
CORS_ORIGINS=https://yourdomain.com

# Server
HOST=0.0.0.0
PORT=8000
WORKERS=4
```

### Nginx Configuration
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    # Frontend
    location / {
        root /var/www/frontend;
        try_files $uri $uri/ /index.html;
    }

    # Backend API
    location /api/ {
        proxy_pass http://localhost:8000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 📊 Database Migration

### SQLite to PostgreSQL
1. Install PostgreSQL dependencies:
   ```bash
   pip install psycopg2-binary
   ```

2. Update `main.py`:
   ```python
   DATABASE_URL = "postgresql://user:password@localhost/products"
   ```

3. Run migrations:
   ```bash
   alembic upgrade head
   ```

## 🔒 Security Considerations

1. **HTTPS**: Use SSL certificates (Let's Encrypt)
2. **CORS**: Configure allowed origins for production
3. **Rate Limiting**: Implement API rate limiting
4. **Authentication**: Add JWT or OAuth
5. **Input Validation**: Ensure all inputs are validated
6. **Database Security**: Use connection pooling and prepared statements

## 📈 Monitoring

### Health Checks
- Backend: `GET /health`
- Frontend: Check if static files are served

### Logging
```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
```

### Metrics
Consider adding:
- Prometheus metrics
- Application performance monitoring (APM)
- Error tracking (Sentry)

## 🚨 Troubleshooting

### Common Issues
1. **Port conflicts**: Change ports in configuration
2. **Database connection**: Check connection strings
3. **CORS errors**: Update allowed origins
4. **Static files**: Ensure proper nginx configuration

### Debug Mode
```bash
# Enable debug logging
uvicorn main:app --reload --log-level debug
```

## 📋 Pre-deployment Checklist

- [ ] Environment variables configured
- [ ] Database migrations completed
- [ ] CORS origins updated
- [ ] SSL certificates installed
- [ ] Health checks working
- [ ] Error handling tested
- [ ] Performance tested
- [ ] Security review completed
