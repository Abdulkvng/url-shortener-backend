# 🔗 URL Shortener Service

A lightweight, containerized URL shortening service built with Flask and Redis for high-performance link management.

## 🏗️ Architecture

### Core Components
- **🐍 Flask Web Framework**: Handles HTTP routing and request processing
- **📦 Redis Database**: In-memory key-value store for URL mappings
- **🌐 RESTful API**: JSON-based endpoints for programmatic access
- **🎨 Web Interface**: HTML template rendering for user interaction

### System Design
```
Client Request → Flask Application → Redis Storage → Response
```

## 🚀 Features

- ⚡ **High Performance**: Redis-backed storage for sub-millisecond lookups
- 🔀 **Hash-based ID Generation**: Deterministic 6-character identifiers
- 🌍 **Cross-Origin Support**: Handles both form and JSON requests
- 🐳 **Container Ready**: Configured for Docker deployment
- 🔍 **Error Handling**: Graceful 404 responses for invalid URLs

## 📋 Technical Specifications

### Dependencies
```python
Flask==2.3.x      # Web framework
redis==4.5.x      # Redis client library
```

### Network Configuration
- **Application Port**: `5001`
- **Redis Connection**: `redis:6379` (containerized) or `localhost:6379` (local)
- **Host Binding**: `0.0.0.0` (accepts external connections)

### API Endpoints

#### `POST /shorten`
Generates a shortened URL from a long URL.

**Request Format:**
```json
{
  "url": "https://example.com/very/long/url/path"
}
```

**Response:**
```json
{
  "short_url": "http://localhost:5001/a1b2c3"
}
```

#### `GET /<short_id>`
Redirects to the original URL using the 6-character identifier.

**Response:** HTTP 301/302 redirect or 404 error

#### `GET /`
Serves the web interface template (`index.html`).

## ⚙️ Implementation Details

### URL ID Generation Algorithm
```python
short_id = str(abs(hash(url)))[:6]
```
- Uses Python's built-in hash function
- Converts to absolute value to handle negative hashes
- Truncates to 6 characters for manageable URLs
- **Note**: Hash collisions possible but statistically rare for typical use

### Redis Storage Schema
- **Key**: 6-character hash string
- **Value**: Original URL (UTF-8 encoded)
- **TTL**: No expiration (persistent storage)

### Error Handling
- Invalid short IDs return `{"error": "URL not found"}` with HTTP 404
- Missing URLs in requests handled gracefully
- Redis connection failures will raise exceptions (no graceful degradation)

## 🐳 Deployment

### Docker Compose Setup
```yaml
services:
  app:
    build: .
    ports:
      - "5001:5001"
    depends_on:
      - redis
  
  redis:
    image: redis:alpine
    ports:
      - "6379:6379"
```

### Environment Variables
- `FLASK_ENV=production` (recommended for production)
- `REDIS_URL=redis://redis:6379/0` (optional override)

## 🔧 Development Setup

1. **Install Dependencies**:
   ```bash
   pip install flask redis
   ```

2. **Start Redis**:
   ```bash
   redis-server
   ```

3. **Run Application**:
   ```bash
   python app.py
   ```

4. **Access Service**:
   - Web Interface: `http://localhost:5001`
   - API Endpoint: `http://localhost:5001/shorten`

## 📊 Performance Characteristics

- **Throughput**: Limited by Flask's single-threaded nature (consider Gunicorn for production)
- **Latency**: ~1-5ms per request (Redis lookup time)
- **Scalability**: Horizontal scaling possible with shared Redis instance
- **Memory Usage**: Minimal Flask footprint + Redis key storage

## ⚠️ Production Considerations

### Security
- No input validation on URLs (accepts any string)
- No rate limiting implemented
- No authentication/authorization
- Consider adding URL validation regex

### Reliability
- No Redis connection pooling
- No failover/backup Redis instance
- Missing health check endpoints
- No logging/monitoring integration

### Recommended Enhancements
- Add URL validation and sanitization
- Implement rate limiting (Flask-Limiter)
- Add analytics/click tracking
- Include custom short ID support
- Add bulk URL processing endpoints

## 📝 License

MIT License - See LICENSE file for details.

Built by [Abdulrahman Sadiq](https://kvng.dev/).
