# Currency Chest Management Information System (MIS)

[![Live Demo](https://img.shields.io/badge/🌐_Live_Demo-Available-brightgreen)](https://your-username.github.io/currency-chest-mis)
[![Python](https://img.shields.io/badge/Python-3.8+-blue)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.0+-red)](https://flask.palletsprojects.com)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.0+-purple)](https://getbootstrap.com)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

> **A comprehensive real-time management system for currency chest operations, handling daily cash indent and offload requests for 62 branches with automated route planning and vehicle tracking.**

![Currency Chest MIS Dashboard](https://via.placeholder.com/800x400/667eea/ffffff?text=Currency+Chest+MIS+Dashboard)

## Features

### Core Functionality
- **Real-time Dashboard**: Live operations overview with auto-updating statistics
- **Cash Request Management**: Complete indent/offload workflow with approval system
- **Branch Management**: 62 branches with CRL tracking and route assignments
- **Route Planning**: 6 optimized routes covering Monday-Saturday operations
- **Vehicle Tracking**: Real-time monitoring of cash transportation
- **Analytics & Reporting**: Comprehensive reports with interactive charts

### User Experience
- **Modern UI**: Beautiful, responsive design with smooth animations
- **Mobile-First**: Perfect experience on all devices
- **Real-time Updates**: Live notifications and status updates
- **Smart Search**: Advanced filtering and search capabilities
- **Keyboard Shortcuts**: Power user features (Ctrl+D, Ctrl+N, Ctrl+H)
- **User-Friendly**: Intuitive interface requiring no training

## Live Demo

**[View Live Demo](https://your-username.github.io/currency-chest-mis)**

### Demo Credentials:
- **System**: Fully functional with sample data
- **Branches**: 62 realistic Mumbai branches
- **Sample Data**: Complete with requests, movements, and transactions
- **Backend**: Python Flask with SQLAlchemy ORM
- **Frontend**: Bootstrap 5 with responsive design
- **Database**: SQLite (easily upgradeable to PostgreSQL/MySQL)
- **Charts**: Chart.js for analytics visualization
- **UI Components**: Font Awesome icons, modern card-based layout

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Quick Start
1. **Clone/Download** the project files
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application**:
   ```bash
   python app.py
   ```
4. **Access the system**: Open http://localhost:5000 in your browser

### Initial Setup
- The system automatically creates sample data with 62 branches and 6 routes
- Routes are distributed across Monday-Saturday (excluding holidays and 2nd/4th Saturdays)
- Each route covers 10-11 branches on average

## Usage Guide

### Daily Operations Workflow

#### 1. Morning Setup (Before 10 AM)
- Review overnight requests on the dashboard
- Check pending cash indent/offload requests
- Verify vehicle assignments and driver availability
- Plan daily routes based on approved requests

#### 2. Request Management
- **Add New Requests**: Branches submit cash requirements via the system
- **Approval Process**: Review and approve/reject requests
- **Priority Handling**: Mark urgent requests as high priority
- **Denomination Planning**: Specify cash denomination requirements

#### 3. Vehicle Operations
- **Start Movements**: Initiate daily vehicle movements
- **Track Progress**: Monitor real-time vehicle locations and status
- **Update Status**: Mark branches as visited and cash transferred
- **Complete Routes**: Close daily operations with final reconciliation

#### 4. End-of-Day Reporting
- Generate daily summary reports
- Review route efficiency and performance
- Update branch CRL status
- Plan next day operations

### Key Screens

#### Dashboard
- Real-time overview of daily operations
- Pending requests and vehicle status
- Quick action buttons for common tasks
- Live statistics and KPIs

#### Cash Requests
- Submit new indent/offload requests
- Track request status and approval workflow
- Filter by date, status, and branch
- Denomination breakdown and calculations

#### Branch Management
- View all 62 branches with CRL status
- Filter by route, location, and CRL utilization
- Update branch information and contact details
- Monitor branch performance metrics

#### Route Planning
- Weekly route schedule overview
- Vehicle and driver assignments
- Branch sequence optimization
- Route efficiency analysis

#### Vehicle Movements
- Real-time vehicle tracking
- Movement status updates
- Cash transportation monitoring
- Route completion tracking

#### Reports & Analytics
- Daily, weekly, and monthly summaries
- Branch-wise performance analysis
- Route efficiency reports
- Cash flow analytics
- KPI dashboards with charts

## Configuration

### Branch Setup
- Add/modify branch information in the system
- Set CRL limits and current cash levels
- Assign branches to appropriate routes
- Update contact information and locations

### Route Configuration
- Modify route schedules and assignments
- Optimize branch sequences for efficiency
- Update vehicle and driver information
- Set estimated completion times

### System Settings
- Configure working days and holidays
- Set approval workflows and permissions
- Customize report templates
- Define alert thresholds

## API Endpoints

### Core Operations
- `GET /` - Dashboard with real-time data
- `GET /cash_requests` - View and filter cash requests
- `POST /add_request` - Submit new cash request
- `POST /update_request_status` - Update request status
- `GET /branches` - Branch management interface
- `GET /routes` - Route planning and management
- `GET /vehicle_movements` - Vehicle tracking
- `GET /reports` - Analytics and reporting

### Data APIs
- `GET /api/daily_summary` - Daily operations summary
- Real-time status updates for dashboard
- Export functionality for reports

## Security Features

- Input validation and sanitization
- SQL injection prevention with ORM
- CSRF protection on forms
- Secure session management
- Audit trail for all transactions

## Performance Optimization

- Efficient database queries with proper indexing
- Real-time updates without full page refresh
- Responsive design for mobile access
- Caching for frequently accessed data
- Optimized route calculations

## Customization Options

### UI Customization
- Modern gradient-based design
- Responsive Bootstrap components
- Customizable color schemes
- Interactive charts and graphs

### Business Logic
- Configurable approval workflows
- Custom validation rules
- Flexible reporting parameters
- Extensible data models

## Troubleshooting

### Common Issues
1. **Database Connection**: Ensure SQLite file permissions
2. **Port Conflicts**: Change port in app.py if 5000 is occupied
3. **Missing Dependencies**: Run `pip install -r requirements.txt`
4. **Browser Compatibility**: Use modern browsers for best experience

### Support
- Check application logs for error details
- Verify all dependencies are installed correctly
- Ensure proper file permissions for database operations

## Future Enhancements

### Planned Features
- **GPS Integration**: Real-time vehicle location tracking
- **Mobile App**: Native mobile application for field operations
- **SMS Notifications**: Automated alerts for critical events
- **Advanced Analytics**: Machine learning for route optimization
- **Integration APIs**: Connect with core banking systems
- **Multi-user Support**: Role-based access control
- **Backup & Recovery**: Automated data backup solutions

### Scalability
- Database migration to PostgreSQL for larger operations
- Load balancing for high-traffic scenarios
- Microservices architecture for complex deployments
- Cloud deployment options (AWS, Azure, GCP)

## License

This system is designed for internal banking operations and currency chest management. Ensure compliance with banking regulations and security standards in your jurisdiction.

---

**Developed for efficient currency chest operations with real-time monitoring and comprehensive reporting capabilities.**
