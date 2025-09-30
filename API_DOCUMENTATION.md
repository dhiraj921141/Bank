# Currency Chest MIS - API Documentation

## API Endpoints

### 🏠 Web Interface Endpoints

#### Dashboard and Navigation
- `GET /` - Main dashboard with real-time overview
- `GET /branches` - Branch management interface
- `GET /routes` - Route planning and management
- `GET /cash_requests` - Cash request management
- `GET /vehicle_movements` - Vehicle tracking interface
- `GET /reports` - Analytics and reporting dashboard

#### Cash Request Management
- `GET /add_request` - Form to add new cash request
- `POST /add_request` - Submit new cash request
- `POST /update_request_status` - Update request status

### 📊 API Data Endpoints

#### Daily Operations API
```
GET /api/daily_summary?date=YYYY-MM-DD
```
**Response:**
```json
{
  "date": "2025-09-29",
  "total_indent_requests": 12,
  "total_offload_requests": 8,
  "total_indent_amount": 4520000.0,
  "total_offload_amount": 2870000.0,
  "pending_requests": 3,
  "approved_requests": 15,
  "completed_requests": 2
}
```

#### Branch Status API
```
GET /api/branch_status/<branch_id>
```
**Response:**
```json
{
  "branch_code": "BR001",
  "branch_name": "Main Branch",
  "current_cash": 2000000.0,
  "crl_limit": 5000000.0,
  "utilization_percent": 40.0,
  "recent_requests": [
    {
      "id": 1,
      "type": "indent",
      "amount": 500000.0,
      "status": "completed",
      "date": "2025-09-29"
    }
  ]
}
```

#### Route Efficiency API
```
GET /api/route_efficiency
```
**Response:**
```json
[
  {
    "route_name": "Route A",
    "day_of_week": "Monday",
    "branches_count": 10,
    "avg_time_hours": 6.5,
    "success_rate": 95.0,
    "vehicle_number": "MH12AB1234"
  }
]
```

### 🔐 Request/Response Formats

#### Cash Request Submission
```
POST /add_request
Content-Type: application/json

{
  "branch_id": 1,
  "request_date": "2025-09-29",
  "request_type": "indent",
  "amount": 500000.0,
  "denomination_details": "{\"2000\": 50, \"500\": 100}",
  "priority": "normal",
  "remarks": "Regular cash requirement",
  "requested_by": "Branch Manager"
}
```

#### Status Update Request
```
POST /update_request_status
Content-Type: application/json

{
  "request_id": 1,
  "status": "approved",
  "approved_by": "Currency Chest Manager"
}
```

### 📋 Data Models

#### Branch Model
```json
{
  "id": 1,
  "branch_code": "BR001",
  "branch_name": "Main Branch",
  "location": "Mumbai Central",
  "contact_person": "John Doe",
  "phone": "+91 9876543210",
  "email": "branch@bank.com",
  "crl_limit": 5000000.0,
  "current_cash": 2000000.0,
  "route_id": 1,
  "is_active": true,
  "created_at": "2025-09-29T10:00:00Z"
}
```

#### Cash Request Model
```json
{
  "id": 1,
  "branch_id": 1,
  "request_date": "2025-09-29",
  "request_type": "indent",
  "amount": 500000.0,
  "denomination_details": "{\"2000\": 50, \"500\": 100}",
  "priority": "normal",
  "status": "pending",
  "remarks": "Regular requirement",
  "requested_by": "Branch Manager",
  "approved_by": null,
  "created_at": "2025-09-29T09:00:00Z",
  "updated_at": "2025-09-29T09:00:00Z"
}
```

#### Route Model
```json
{
  "id": 1,
  "route_name": "Route A",
  "day_of_week": "Monday",
  "vehicle_number": "MH12AB1234",
  "driver_name": "Driver Name",
  "driver_phone": "+91 9876543210",
  "estimated_time": "6-8 hours",
  "is_active": true
}
```

#### Vehicle Movement Model
```json
{
  "id": 1,
  "route_id": 1,
  "movement_date": "2025-09-29",
  "start_time": "2025-09-29T09:00:00Z",
  "end_time": "2025-09-29T16:00:00Z",
  "total_cash_sent": 1500000.0,
  "total_cash_collected": 800000.0,
  "status": "completed",
  "remarks": "All branches covered successfully"
}
```

### 🔍 Query Parameters

#### Cash Requests Filtering
```
GET /cash_requests?date=2025-09-29&status=pending
```
- `date`: Filter by request date (YYYY-MM-DD)
- `status`: Filter by status (pending, approved, dispatched, completed)

#### Vehicle Movements Filtering
```
GET /vehicle_movements?date=2025-09-29&status=in_transit
```
- `date`: Filter by movement date (YYYY-MM-DD)
- `status`: Filter by status (planned, in_transit, completed)

### ⚡ Real-time Features

#### Auto-refresh Intervals
- **Dashboard**: Updates every 30 seconds
- **Vehicle Movements**: Updates every 2 minutes when vehicles are in transit
- **Cash Requests**: Manual refresh or real-time updates on status changes

#### WebSocket Support (Future Enhancement)
```javascript
// Example WebSocket connection for real-time updates
const socket = new WebSocket('ws://localhost:5000/ws');
socket.onmessage = function(event) {
    const data = JSON.parse(event.data);
    updateDashboard(data);
};
```

### 🚨 Error Handling

#### Standard Error Responses
```json
{
  "success": false,
  "message": "Error description",
  "error_code": "ERROR_CODE"
}
```

#### Common Error Codes
- `BRANCH_NOT_FOUND`: Branch ID does not exist
- `INVALID_REQUEST_TYPE`: Request type must be 'indent' or 'offload'
- `INSUFFICIENT_DATA`: Required fields missing
- `INVALID_DATE_FORMAT`: Date must be in YYYY-MM-DD format
- `UNAUTHORIZED_ACTION`: User not authorized for this action

### 📊 Response Status Codes

- `200 OK`: Successful request
- `201 Created`: Resource created successfully
- `400 Bad Request`: Invalid request data
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

### 🔒 Security Considerations

#### Authentication (Future Enhancement)
```python
# Example JWT token authentication
@app.before_request
def verify_token():
    if request.endpoint in protected_endpoints:
        token = request.headers.get('Authorization')
        if not verify_jwt_token(token):
            return jsonify({'error': 'Unauthorized'}), 401
```

#### Input Validation
- All inputs are validated before processing
- SQL injection prevention through ORM
- XSS protection through template escaping
- CSRF protection on forms

### 📱 Mobile API Considerations

#### Optimized Endpoints for Mobile
```
GET /api/mobile/dashboard - Lightweight dashboard data
GET /api/mobile/requests - Paginated request list
POST /api/mobile/quick_request - Simplified request submission
```

#### Response Compression
- Gzip compression enabled for all API responses
- Minimal data transfer for mobile networks
- Cached responses where appropriate

### 🔧 Development and Testing

#### API Testing with curl
```bash
# Get daily summary
curl -X GET "http://localhost:5000/api/daily_summary?date=2025-09-29"

# Submit new request
curl -X POST "http://localhost:5000/add_request" \
  -H "Content-Type: application/json" \
  -d '{"branch_id": 1, "request_type": "indent", "amount": 500000}'

# Update request status
curl -X POST "http://localhost:5000/update_request_status" \
  -H "Content-Type: application/json" \
  -d '{"request_id": 1, "status": "approved"}'
```

#### API Testing with Python
```python
import requests

# Test daily summary endpoint
response = requests.get('http://localhost:5000/api/daily_summary')
print(response.json())

# Test branch status endpoint
response = requests.get('http://localhost:5000/api/branch_status/1')
print(response.json())
```

---

**This API documentation provides comprehensive information for integrating with and extending the Currency Chest MIS system.**
