// Currency Chest MIS - JavaScript Backend Replacement
// This file replaces Flask backend functionality with client-side JavaScript

// Mock Database - Comprehensive Sample Data
const mockDatabase = {
    branches: [],
    routes: [],
    cashRequests: [],
    vehicleMovements: [],
    transactionLogs: []
};

// Initialize Mock Database
function initializeMockDatabase() {
    console.log("🔄 Initializing mock database with comprehensive sample data...");
    
    // Routes Data
    const routesData = [
        {
            id: 1,
            route_name: 'Route A - Central Mumbai',
            day_of_week: 'Monday',
            vehicle_number: 'MH12AB1234',
            driver_name: 'Rajesh Kumar',
            driver_phone: '+91 9876543210',
            estimated_time: '6-7 hours',
            is_active: true
        },
        {
            id: 2,
            route_name: 'Route B - Western Suburbs',
            day_of_week: 'Tuesday',
            vehicle_number: 'MH12CD5678',
            driver_name: 'Suresh Patil',
            driver_phone: '+91 9876543211',
            estimated_time: '7-8 hours',
            is_active: true
        },
        {
            id: 3,
            route_name: 'Route C - Eastern Mumbai',
            day_of_week: 'Wednesday',
            vehicle_number: 'MH12AB1234',
            driver_name: 'Rajesh Kumar',
            driver_phone: '+91 9876543210',
            estimated_time: '6-7 hours',
            is_active: true
        },
        {
            id: 4,
            route_name: 'Route D - Navi Mumbai',
            day_of_week: 'Thursday',
            vehicle_number: 'MH12CD5678',
            driver_name: 'Suresh Patil',
            driver_phone: '+91 9876543211',
            estimated_time: '7-8 hours',
            is_active: true
        },
        {
            id: 5,
            route_name: 'Route E - Thane District',
            day_of_week: 'Friday',
            vehicle_number: 'MH12AB1234',
            driver_name: 'Rajesh Kumar',
            driver_phone: '+91 9876543210',
            estimated_time: '8-9 hours',
            is_active: true
        },
        {
            id: 6,
            route_name: 'Route F - Extended Areas',
            day_of_week: 'Saturday',
            vehicle_number: 'MH12CD5678',
            driver_name: 'Suresh Patil',
            driver_phone: '+91 9876543211',
            estimated_time: '6-7 hours',
            is_active: true
        }
    ];
    
    mockDatabase.routes = routesData;
    
    // Mumbai Areas for Realistic Branches
    const mumbaiAreas = [
        'Andheri East', 'Andheri West', 'Bandra East', 'Bandra West', 'Borivali East', 'Borivali West',
        'Chembur', 'Dadar East', 'Dadar West', 'Ghatkopar East', 'Ghatkopar West', 'Goregaon East',
        'Goregaon West', 'Jogeshwari East', 'Jogeshwari West', 'Juhu', 'Khar East', 'Khar West',
        'Kurla East', 'Kurla West', 'Malad East', 'Malad West', 'Matunga East', 'Matunga West',
        'Mulund East', 'Mulund West', 'Powai', 'Santacruz East', 'Santacruz West', 'Vashi',
        'Nerul', 'Belapur', 'Kharghar', 'Panvel', 'Thane West', 'Thane East', 'Kalyan East',
        'Kalyan West', 'Dombivli East', 'Dombivli West', 'Ulhasnagar', 'Ambarnath', 'Badlapur',
        'Vikhroli East', 'Vikhroli West', 'Kanjurmarg East', 'Kanjurmarg West', 'Bhandup East',
        'Bhandup West', 'Nahur', 'Airoli', 'Ghansoli', 'Koparkhairane', 'Turbhe', 'Sanpada',
        'Juinagar', 'Seawoods', 'Kamothe', 'Kalamboli', 'Ulwe', 'Dronagiri', 'Taloja', 'Rasayani'
    ];
    
    // Manager Names
    const managerNames = [
        'Rajesh Sharma', 'Priya Patel', 'Amit Kumar', 'Sunita Desai', 'Vikram Singh', 'Meera Joshi',
        'Ravi Gupta', 'Kavita Nair', 'Suresh Reddy', 'Anjali Mehta', 'Deepak Agarwal', 'Pooja Shah',
        'Manoj Tiwari', 'Rekha Iyer', 'Sanjay Kulkarni', 'Neha Chopra', 'Arun Mishra', 'Shweta Rao',
        'Rohit Jain', 'Madhuri Bhatt', 'Kiran Pandey', 'Sushma Verma', 'Ajay Thakur', 'Ritu Saxena',
        'Vinod Yadav', 'Geeta Sinha', 'Prakash Dubey', 'Nisha Bansal', 'Ramesh Gupta', 'Seema Arora',
        'Mukesh Agrawal', 'Vandana Jha', 'Ashok Pandya', 'Usha Malhotra', 'Naveen Kapoor', 'Renu Bhatia',
        'Satish Goyal', 'Manju Srivastava', 'Dinesh Mittal', 'Lata Khanna', 'Yogesh Bajaj', 'Sudha Goel',
        'Harish Singhal', 'Kalpana Dixit', 'Mohan Chandra', 'Asha Tripathi', 'Nitin Ahluwalia', 'Shanti Devi',
        'Rajeev Bhardwaj', 'Kamala Prasad', 'Sunil Mathur', 'Pushpa Aggarwal', 'Mahesh Chawla', 'Sarita Jindal',
        'Pankaj Sethi', 'Urmila Gupta', 'Lalit Sharma', 'Mala Sood', 'Subhash Khurana', 'Nirmala Jain',
        'Girish Tandon', 'Savita Kohli'
    ];
    
    // Generate 62 Branches
    for (let i = 1; i <= 62; i++) {
        const route = routesData[(i - 1) % routesData.length];
        const area = mumbaiAreas[i - 1] || `Area ${i}`;
        const manager = managerNames[i - 1] || `Manager ${i}`;
        
        // Generate realistic CRL data
        const crlLimits = [3000000, 5000000, 7000000, 10000000]; // 30L, 50L, 70L, 1Cr
        const crlLimit = crlLimits[Math.floor(Math.random() * crlLimits.length)];
        const currentCash = Math.floor(Math.random() * (crlLimit * 0.6) + (crlLimit * 0.2)); // 20-80% utilization
        
        const branch = {
            id: i,
            branch_code: `BR${String(i).padStart(3, '0')}`,
            branch_name: `${area} Branch`,
            location: area,
            contact_person: manager,
            phone: `+91 98765432${String(i).padStart(2, '0')}`,
            email: `br${String(i).padStart(3, '0')}@bank.com`,
            crl_limit: crlLimit,
            current_cash: currentCash,
            route_id: route.id,
            is_active: true,
            created_at: new Date().toISOString()
        };
        
        mockDatabase.branches.push(branch);
    }
    
    // Generate Cash Requests
    const today = new Date();
    const yesterday = new Date(today);
    yesterday.setDate(yesterday.getDate() - 1);
    
    const requestTypes = ['indent', 'offload'];
    const priorities = ['high', 'normal', 'low'];
    const statuses = ['pending', 'approved', 'dispatched', 'completed'];
    
    let requestId = 1;
    
    // Generate requests for today and yesterday
    [yesterday, today].forEach(day => {
        const numRequests = Math.floor(Math.random() * 8) + 8; // 8-15 requests per day
        
        for (let i = 0; i < numRequests; i++) {
            const branch = mockDatabase.branches[Math.floor(Math.random() * mockDatabase.branches.length)];
            const requestType = requestTypes[Math.floor(Math.random() * requestTypes.length)];
            
            // Generate realistic amounts
            let amount;
            if (requestType === 'indent') {
                const indentAmounts = [500000, 1000000, 1500000, 2000000, 2500000]; // 5L to 25L
                amount = indentAmounts[Math.floor(Math.random() * indentAmounts.length)];
            } else {
                const offloadAmounts = [300000, 500000, 800000, 1200000, 1500000]; // 3L to 15L
                amount = offloadAmounts[Math.floor(Math.random() * offloadAmounts.length)];
            }
            
            // Status distribution
            let status;
            if (day.toDateString() === yesterday.toDateString()) {
                status = ['completed', 'completed', 'completed', 'dispatched'][Math.floor(Math.random() * 4)];
            } else {
                status = ['pending', 'pending', 'approved', 'dispatched'][Math.floor(Math.random() * 4)];
            }
            
            const request = {
                id: requestId++,
                branch_id: branch.id,
                request_date: day.toISOString().split('T')[0],
                request_type: requestType,
                amount: amount,
                denomination_details: '{"2000": 50, "500": 100, "200": 150, "100": 200}',
                priority: priorities[Math.floor(Math.random() * priorities.length)],
                status: status,
                remarks: `Regular ${requestType} request for ${branch.branch_name}`,
                requested_by: branch.contact_person,
                approved_by: status !== 'pending' ? 'Currency Chest Manager' : null,
                created_at: new Date(day.getTime() + Math.random() * 2 * 60 * 60 * 1000).toISOString(), // Random time during day
                updated_at: new Date(day.getTime() + Math.random() * 8 * 60 * 60 * 1000).toISOString()
            };
            
            mockDatabase.cashRequests.push(request);
        }
    });
    
    // Generate Vehicle Movements for last 7 days
    for (let dayOffset = 0; dayOffset < 7; dayOffset++) {
        const movementDate = new Date(today);
        movementDate.setDate(movementDate.getDate() - dayOffset);
        
        if (movementDate.getDay() !== 0) { // Skip Sundays
            const route = routesData[movementDate.getDay() - 1] || routesData[0];
            
            let status, startTime, endTime;
            if (dayOffset === 0) { // Today
                status = ['planned', 'in_transit'][Math.floor(Math.random() * 2)];
                startTime = new Date(movementDate);
                startTime.setHours(9, 0, 0, 0);
                endTime = status === 'in_transit' ? null : new Date(startTime.getTime() + 7 * 60 * 60 * 1000);
            } else if (dayOffset === 1) { // Yesterday
                status = ['in_transit', 'completed'][Math.floor(Math.random() * 2)];
                startTime = new Date(movementDate);
                startTime.setHours(9, 0, 0, 0);
                endTime = status === 'completed' ? new Date(startTime.getTime() + (6 + Math.random() * 2) * 60 * 60 * 1000) : null;
            } else { // Older dates
                status = 'completed';
                startTime = new Date(movementDate);
                startTime.setHours(9, 0, 0, 0);
                endTime = new Date(startTime.getTime() + (6 + Math.random() * 2) * 60 * 60 * 1000);
            }
            
            const movement = {
                id: dayOffset + 1,
                route_id: route.id,
                movement_date: movementDate.toISOString().split('T')[0],
                start_time: startTime ? startTime.toISOString() : null,
                end_time: endTime ? endTime.toISOString() : null,
                total_cash_sent: Math.floor(Math.random() * 10000000) + 5000000, // 50L to 1.5Cr
                total_cash_collected: Math.floor(Math.random() * 6000000) + 2000000, // 20L to 80L
                status: status,
                remarks: `Route ${route.route_name} - ${movementDate.toLocaleDateString('en-US', { weekday: 'long' })} operations`
            };
            
            mockDatabase.vehicleMovements.push(movement);
        }
    }
    
    // Generate Transaction Logs
    const completedRequests = mockDatabase.cashRequests.filter(req => 
        req.status === 'completed' || req.status === 'dispatched'
    );
    
    completedRequests.forEach((request, index) => {
        const log = {
            id: index + 1,
            branch_id: request.branch_id,
            request_id: request.id,
            transaction_type: request.request_type,
            amount: request.amount,
            transaction_date: request.updated_at,
            processed_by: 'Currency Chest System',
            remarks: `${request.request_type.charAt(0).toUpperCase() + request.request_type.slice(1)} transaction completed`
        };
        
        mockDatabase.transactionLogs.push(log);
    });
    
    console.log("✅ Mock database initialized successfully!");
    console.log(`📊 Data Summary:
    - Branches: ${mockDatabase.branches.length}
    - Routes: ${mockDatabase.routes.length}
    - Cash Requests: ${mockDatabase.cashRequests.length}
    - Vehicle Movements: ${mockDatabase.vehicleMovements.length}
    - Transaction Logs: ${mockDatabase.transactionLogs.length}`);
}

// API Functions (replacing Flask routes)
const API = {
    // Dashboard data
    getDashboardData: function() {
        const today = new Date().toISOString().split('T')[0];
        const todayRequests = mockDatabase.cashRequests.filter(req => req.request_date === today);
        const pendingRequests = mockDatabase.cashRequests.filter(req => req.status === 'pending').length;
        const todayMovements = mockDatabase.vehicleMovements.filter(mov => mov.movement_date === today);
        
        const totalCashToSend = todayRequests
            .filter(req => req.request_type === 'indent')
            .reduce((sum, req) => sum + req.amount, 0);
        
        const totalCashToCollect = todayRequests
            .filter(req => req.request_type === 'offload')
            .reduce((sum, req) => sum + req.amount, 0);
        
        return {
            today_requests: todayRequests,
            pending_requests: pendingRequests,
            today_movements: todayMovements,
            total_cash_to_send: totalCashToSend,
            total_cash_to_collect: totalCashToCollect,
            today: today
        };
    },
    
    // Get all branches
    getBranches: function() {
        return mockDatabase.branches.filter(branch => branch.is_active);
    },
    
    // Get all routes
    getRoutes: function() {
        return mockDatabase.routes.filter(route => route.is_active);
    },
    
    // Get cash requests with filters
    getCashRequests: function(dateFilter = null, statusFilter = 'all') {
        let requests = mockDatabase.cashRequests;
        
        if (dateFilter) {
            requests = requests.filter(req => req.request_date === dateFilter);
        }
        
        if (statusFilter !== 'all') {
            requests = requests.filter(req => req.status === statusFilter);
        }
        
        return requests.sort((a, b) => new Date(b.created_at) - new Date(a.created_at));
    },
    
    // Add new request
    addRequest: function(requestData) {
        const newRequest = {
            id: mockDatabase.cashRequests.length + 1,
            branch_id: parseInt(requestData.branch_id),
            request_date: requestData.request_date,
            request_type: requestData.request_type,
            amount: parseFloat(requestData.amount),
            denomination_details: requestData.denomination_details || '',
            priority: requestData.priority || 'normal',
            status: 'pending',
            remarks: requestData.remarks || '',
            requested_by: requestData.requested_by || '',
            approved_by: null,
            created_at: new Date().toISOString(),
            updated_at: new Date().toISOString()
        };
        
        mockDatabase.cashRequests.push(newRequest);
        return { success: true, message: 'Request added successfully', request: newRequest };
    },
    
    // Update request status
    updateRequestStatus: function(requestId, newStatus, approvedBy = null) {
        const request = mockDatabase.cashRequests.find(req => req.id === parseInt(requestId));
        if (request) {
            request.status = newStatus;
            request.updated_at = new Date().toISOString();
            if (approvedBy) {
                request.approved_by = approvedBy;
            }
            return { success: true, message: 'Status updated successfully' };
        }
        return { success: false, message: 'Request not found' };
    },
    
    // Get vehicle movements
    getVehicleMovements: function(dateFilter = null) {
        let movements = mockDatabase.vehicleMovements;
        
        if (dateFilter) {
            movements = movements.filter(mov => mov.movement_date === dateFilter);
        }
        
        return movements;
    },
    
    // Get daily summary
    getDailySummary: function(date = null) {
        const targetDate = date || new Date().toISOString().split('T')[0];
        const requests = mockDatabase.cashRequests.filter(req => req.request_date === targetDate);
        
        return {
            date: targetDate,
            total_indent_requests: requests.filter(r => r.request_type === 'indent').length,
            total_offload_requests: requests.filter(r => r.request_type === 'offload').length,
            total_indent_amount: requests.filter(r => r.request_type === 'indent').reduce((sum, r) => sum + r.amount, 0),
            total_offload_amount: requests.filter(r => r.request_type === 'offload').reduce((sum, r) => sum + r.amount, 0),
            pending_requests: requests.filter(r => r.status === 'pending').length,
            approved_requests: requests.filter(r => r.status === 'approved').length,
            completed_requests: requests.filter(r => r.status === 'completed').length
        };
    },
    
    // Get branch status
    getBranchStatus: function(branchId) {
        const branch = mockDatabase.branches.find(b => b.id === parseInt(branchId));
        if (!branch) return null;
        
        const recentRequests = mockDatabase.cashRequests
            .filter(req => req.branch_id === parseInt(branchId))
            .sort((a, b) => new Date(b.created_at) - new Date(a.created_at))
            .slice(0, 5);
        
        return {
            branch_code: branch.branch_code,
            branch_name: branch.branch_name,
            current_cash: branch.current_cash,
            crl_limit: branch.crl_limit,
            utilization_percent: Math.round((branch.current_cash / branch.crl_limit) * 100 * 100) / 100,
            recent_requests: recentRequests.map(req => ({
                id: req.id,
                type: req.request_type,
                amount: req.amount,
                status: req.status,
                date: req.request_date
            }))
        };
    },
    
    // Get route efficiency
    getRouteEfficiency: function() {
        return mockDatabase.routes.map(route => {
            const movements = mockDatabase.vehicleMovements.filter(mov => mov.route_id === route.id);
            const completedMovements = movements.filter(mov => mov.status === 'completed');
            
            let avgTime = 0;
            let successRate = 0;
            
            if (completedMovements.length > 0) {
                const totalTime = completedMovements.reduce((sum, mov) => {
                    if (mov.start_time && mov.end_time) {
                        const start = new Date(mov.start_time);
                        const end = new Date(mov.end_time);
                        return sum + (end - start) / (1000 * 60 * 60); // Convert to hours
                    }
                    return sum;
                }, 0);
                
                avgTime = totalTime / completedMovements.length;
                successRate = (completedMovements.length / movements.length) * 100;
            }
            
            return {
                route_name: route.route_name,
                day_of_week: route.day_of_week,
                branches_count: mockDatabase.branches.filter(b => b.route_id === route.id).length,
                avg_time_hours: Math.round(avgTime * 100) / 100,
                success_rate: Math.round(successRate * 100) / 100,
                vehicle_number: route.vehicle_number
            };
        });
    }
};

// Utility Functions
function formatCurrency(amount) {
    if (amount >= 10000000) { // 1 Crore
        return `₹${(amount / 10000000).toFixed(1)}Cr`;
    } else if (amount >= 100000) { // 1 Lakh
        return `₹${(amount / 100000).toFixed(0)}L`;
    } else {
        return `₹${amount.toLocaleString('en-IN')}`;
    }
}

function formatDate(dateString) {
    return new Date(dateString).toLocaleDateString('en-IN');
}

function formatDateTime(dateString) {
    return new Date(dateString).toLocaleString('en-IN');
}

// Success/Error Message Functions
function showSuccessMessage(message) {
    const successDiv = document.createElement('div');
    successDiv.className = 'success-message position-fixed';
    successDiv.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
    successDiv.innerHTML = `<i class="fas fa-check-circle me-2"></i>${message}`;
    document.body.appendChild(successDiv);
    setTimeout(() => successDiv.remove(), 4000);
}

function showErrorMessage(message) {
    const errorDiv = document.createElement('div');
    errorDiv.className = 'error-message position-fixed';
    errorDiv.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
    errorDiv.innerHTML = `<i class="fas fa-exclamation-circle me-2"></i>${message}`;
    document.body.appendChild(errorDiv);
    setTimeout(() => errorDiv.remove(), 4000);
}

// Initialize when page loads
document.addEventListener('DOMContentLoaded', function() {
    initializeMockDatabase();
    
    // Set current date in any date inputs
    const dateInputs = document.querySelectorAll('input[type="date"]');
    dateInputs.forEach(input => {
        if (!input.value) {
            input.value = new Date().toISOString().split('T')[0];
        }
    });
    
    // Update current date displays
    const currentDateElements = document.querySelectorAll('.current-date');
    currentDateElements.forEach(element => {
        element.textContent = new Date().toLocaleDateString('en-US', { 
            year: 'numeric', 
            month: 'long', 
            day: 'numeric' 
        });
    });
});

// Export API for use in other files
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { API, mockDatabase, formatCurrency, formatDate, formatDateTime };
}
