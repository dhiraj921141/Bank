from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///currency_chest.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Models
class Branch(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    branch_code = db.Column(db.String(20), unique=True, nullable=False)
    branch_name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    contact_person = db.Column(db.String(100))
    phone = db.Column(db.String(15))
    email = db.Column(db.String(100))
    crl_limit = db.Column(db.Float, default=0.0)
    current_cash = db.Column(db.Float, default=0.0)
    route_id = db.Column(db.Integer, db.ForeignKey('route.id'))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Route(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    route_name = db.Column(db.String(50), nullable=False)
    day_of_week = db.Column(db.String(10), nullable=False)  # Monday, Tuesday, etc.
    vehicle_number = db.Column(db.String(20))
    driver_name = db.Column(db.String(100))
    driver_phone = db.Column(db.String(15))
    estimated_time = db.Column(db.String(20))
    branches = db.relationship('Branch', backref='route', lazy=True)
    is_active = db.Column(db.Boolean, default=True)

class CashRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    branch_id = db.Column(db.Integer, db.ForeignKey('branch.id'), nullable=False)
    request_date = db.Column(db.Date, nullable=False)
    request_type = db.Column(db.String(20), nullable=False)  # 'indent' or 'offload'
    amount = db.Column(db.Float, nullable=False)
    denomination_details = db.Column(db.Text)  # JSON string for denomination breakdown
    priority = db.Column(db.String(10), default='normal')  # high, normal, low
    status = db.Column(db.String(20), default='pending')  # pending, approved, dispatched, completed
    remarks = db.Column(db.Text)
    requested_by = db.Column(db.String(100))
    approved_by = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    branch = db.relationship('Branch', backref='cash_requests')

class VehicleMovement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    route_id = db.Column(db.Integer, db.ForeignKey('route.id'), nullable=False)
    movement_date = db.Column(db.Date, nullable=False)
    start_time = db.Column(db.DateTime)
    end_time = db.Column(db.DateTime)
    total_cash_sent = db.Column(db.Float, default=0.0)
    total_cash_collected = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default='planned')  # planned, in_transit, completed
    remarks = db.Column(db.Text)
    
    route = db.relationship('Route', backref='movements')

class TransactionLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    branch_id = db.Column(db.Integer, db.ForeignKey('branch.id'), nullable=False)
    movement_id = db.Column(db.Integer, db.ForeignKey('vehicle_movement.id'))
    transaction_type = db.Column(db.String(20), nullable=False)  # 'sent' or 'collected'
    amount = db.Column(db.Float, nullable=False)
    denomination_details = db.Column(db.Text)
    transaction_time = db.Column(db.DateTime, default=datetime.utcnow)
    remarks = db.Column(db.Text)
    
    branch = db.relationship('Branch', backref='transactions')
    movement = db.relationship('VehicleMovement', backref='transactions')

# Routes
@app.route('/')
def dashboard():
    today = datetime.now().date()
    
    # Get today's requests
    today_requests = CashRequest.query.filter_by(request_date=today).all()
    
    # Get pending requests
    pending_requests = CashRequest.query.filter_by(status='pending').count()
    
    # Get today's vehicle movements
    today_movements = VehicleMovement.query.filter_by(movement_date=today).all()
    
    # Calculate totals
    total_cash_to_send = sum([req.amount for req in today_requests if req.request_type == 'indent'])
    total_cash_to_collect = sum([req.amount for req in today_requests if req.request_type == 'offload'])
    
    return render_template('dashboard.html', 
                         today_requests=today_requests,
                         pending_requests=pending_requests,
                         today_movements=today_movements,
                         total_cash_to_send=total_cash_to_send,
                         total_cash_to_collect=total_cash_to_collect,
                         today=today)

@app.route('/branches')
def branches():
    branches = Branch.query.filter_by(is_active=True).all()
    return render_template('branches.html', branches=branches)

@app.route('/routes')
def routes():
    routes = Route.query.filter_by(is_active=True).all()
    return render_template('routes.html', routes=routes)

@app.route('/cash_requests')
def cash_requests():
    date_filter = request.args.get('date', datetime.now().strftime('%Y-%m-%d'))
    status_filter = request.args.get('status', 'all')
    
    query = CashRequest.query
    
    if date_filter:
        query = query.filter_by(request_date=datetime.strptime(date_filter, '%Y-%m-%d').date())
    
    if status_filter != 'all':
        query = query.filter_by(status=status_filter)
    
    requests = query.order_by(CashRequest.created_at.desc()).all()
    return render_template('cash_requests.html', requests=requests, 
                         date_filter=date_filter, status_filter=status_filter)

@app.route('/add_request', methods=['GET', 'POST'])
def add_request():
    if request.method == 'POST':
        data = request.get_json()
        
        new_request = CashRequest(
            branch_id=data['branch_id'],
            request_date=datetime.strptime(data['request_date'], '%Y-%m-%d').date(),
            request_type=data['request_type'],
            amount=float(data['amount']),
            denomination_details=data.get('denomination_details', ''),
            priority=data.get('priority', 'normal'),
            remarks=data.get('remarks', ''),
            requested_by=data.get('requested_by', '')
        )
        
        db.session.add(new_request)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Request added successfully'})
    
    branches = Branch.query.filter_by(is_active=True).all()
    return render_template('add_request.html', branches=branches)

@app.route('/update_request_status', methods=['POST'])
def update_request_status():
    data = request.get_json()
    request_id = data['request_id']
    new_status = data['status']
    
    cash_request = CashRequest.query.get(request_id)
    if cash_request:
        cash_request.status = new_status
        cash_request.updated_at = datetime.utcnow()
        if 'approved_by' in data:
            cash_request.approved_by = data['approved_by']
        
        db.session.commit()
        return jsonify({'success': True, 'message': 'Status updated successfully'})
    
    return jsonify({'success': False, 'message': 'Request not found'})

@app.route('/vehicle_movements')
def vehicle_movements():
    date_filter = request.args.get('date', datetime.now().strftime('%Y-%m-%d'))
    movements = VehicleMovement.query.filter_by(
        movement_date=datetime.strptime(date_filter, '%Y-%m-%d').date()
    ).all()
    
    return render_template('vehicle_movements.html', movements=movements, date_filter=date_filter)

@app.route('/reports')
def reports():
    return render_template('reports.html')

@app.route('/help')
def help_page():
    return render_template('help.html')

@app.route('/api/daily_summary')
def daily_summary():
    date_str = request.args.get('date', datetime.now().strftime('%Y-%m-%d'))
    date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
    
    # Get requests for the date
    requests = CashRequest.query.filter_by(request_date=date_obj).all()
    
    summary = {
        'date': date_str,
        'total_indent_requests': len([r for r in requests if r.request_type == 'indent']),
        'total_offload_requests': len([r for r in requests if r.request_type == 'offload']),
        'total_indent_amount': sum([r.amount for r in requests if r.request_type == 'indent']),
        'total_offload_amount': sum([r.amount for r in requests if r.request_type == 'offload']),
        'pending_requests': len([r for r in requests if r.status == 'pending']),
        'approved_requests': len([r for r in requests if r.status == 'approved']),
        'completed_requests': len([r for r in requests if r.status == 'completed'])
    }
    
    return jsonify(summary)

@app.route('/api/branch_status/<int:branch_id>')
def branch_status(branch_id):
    branch = Branch.query.get_or_404(branch_id)
    recent_requests = CashRequest.query.filter_by(branch_id=branch_id).order_by(CashRequest.created_at.desc()).limit(5).all()
    
    status = {
        'branch_code': branch.branch_code,
        'branch_name': branch.branch_name,
        'current_cash': branch.current_cash,
        'crl_limit': branch.crl_limit,
        'utilization_percent': round((branch.current_cash / branch.crl_limit) * 100, 2),
        'recent_requests': [{
            'id': req.id,
            'type': req.request_type,
            'amount': req.amount,
            'status': req.status,
            'date': req.request_date.strftime('%Y-%m-%d')
        } for req in recent_requests]
    }
    
    return jsonify(status)

@app.route('/api/route_efficiency')
def route_efficiency():
    routes = Route.query.all()
    efficiency_data = []
    
    for route in routes:
        movements = VehicleMovement.query.filter_by(route_id=route.id).all()
        completed_movements = [m for m in movements if m.status == 'completed']
        
        if completed_movements:
            avg_time = sum([(m.end_time - m.start_time).total_seconds() / 3600 
                           for m in completed_movements if m.end_time and m.start_time]) / len(completed_movements)
            success_rate = len(completed_movements) / len(movements) * 100
        else:
            avg_time = 0
            success_rate = 0
        
        efficiency_data.append({
            'route_name': route.route_name,
            'day_of_week': route.day_of_week,
            'branches_count': len(route.branches),
            'avg_time_hours': round(avg_time, 2),
            'success_rate': round(success_rate, 2),
            'vehicle_number': route.vehicle_number
        })
    
    return jsonify(efficiency_data)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Add comprehensive sample data if tables are empty
        if Branch.query.count() == 0:
            print("Initializing database with comprehensive sample data...")
            
            # Add sample routes with detailed information
            routes_data = [
                {
                    'route_name': 'Route A - Central Mumbai', 
                    'day_of_week': 'Monday', 
                    'vehicle_number': 'MH12AB1234',
                    'driver_name': 'Rajesh Kumar',
                    'driver_phone': '+91 9876543210',
                    'estimated_time': '6-7 hours'
                },
                {
                    'route_name': 'Route B - Western Suburbs', 
                    'day_of_week': 'Tuesday', 
                    'vehicle_number': 'MH12CD5678',
                    'driver_name': 'Suresh Patil',
                    'driver_phone': '+91 9876543211',
                    'estimated_time': '7-8 hours'
                },
                {
                    'route_name': 'Route C - Eastern Mumbai', 
                    'day_of_week': 'Wednesday', 
                    'vehicle_number': 'MH12AB1234',
                    'driver_name': 'Rajesh Kumar',
                    'driver_phone': '+91 9876543210',
                    'estimated_time': '6-7 hours'
                },
                {
                    'route_name': 'Route D - Navi Mumbai', 
                    'day_of_week': 'Thursday', 
                    'vehicle_number': 'MH12CD5678',
                    'driver_name': 'Suresh Patil',
                    'driver_phone': '+91 9876543211',
                    'estimated_time': '7-8 hours'
                },
                {
                    'route_name': 'Route E - Thane District', 
                    'day_of_week': 'Friday', 
                    'vehicle_number': 'MH12AB1234',
                    'driver_name': 'Rajesh Kumar',
                    'driver_phone': '+91 9876543210',
                    'estimated_time': '8-9 hours'
                },
                {
                    'route_name': 'Route F - Extended Areas', 
                    'day_of_week': 'Saturday', 
                    'vehicle_number': 'MH12CD5678',
                    'driver_name': 'Suresh Patil',
                    'driver_phone': '+91 9876543211',
                    'estimated_time': '6-7 hours'
                }
            ]
            
            for route_data in routes_data:
                route = Route(**route_data)
                db.session.add(route)
            db.session.commit()
            
            # Add realistic sample branches
            routes = Route.query.all()
            
            # Mumbai area names for realistic branch locations
            mumbai_areas = [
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
            ]
            
            # Branch manager names
            manager_names = [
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
            ]
            
            import random
            
            for i in range(1, 63):  # 62 branches
                route = routes[(i-1) % len(routes)]  # Distribute branches across routes
                area = mumbai_areas[i-1] if i-1 < len(mumbai_areas) else f'Area {i}'
                manager = manager_names[i-1] if i-1 < len(manager_names) else f'Manager {i}'
                
                # Generate realistic CRL data
                crl_limit = random.choice([3000000, 5000000, 7000000, 10000000])  # 30L, 50L, 70L, 1Cr
                current_cash = random.randint(int(crl_limit * 0.2), int(crl_limit * 0.8))  # 20-80% utilization
                
                branch = Branch(
                    branch_code=f'BR{i:03d}',
                    branch_name=f'{area} Branch',
                    location=area,
                    contact_person=manager,
                    phone=f'+91 98765432{i:02d}',
                    email=f'br{i:03d}@bank.com',
                    crl_limit=float(crl_limit),
                    current_cash=float(current_cash),
                    route_id=route.id,
                    is_active=True
                )
                db.session.add(branch)
            
            db.session.commit()
            print(f"✅ Added {Branch.query.count()} branches successfully!")
            
            # Add sample cash requests
            branches = Branch.query.all()
            today = datetime.now().date()
            yesterday = today - timedelta(days=1)
            
            sample_requests = []
            request_types = ['indent', 'offload']
            priorities = ['high', 'normal', 'low']
            statuses = ['pending', 'approved', 'dispatched', 'completed']
            
            # Generate requests for today and yesterday
            for day in [yesterday, today]:
                num_requests = random.randint(8, 15)  # 8-15 requests per day
                for _ in range(num_requests):
                    branch = random.choice(branches)
                    request_type = random.choice(request_types)
                    
                    # Generate realistic amounts based on request type
                    if request_type == 'indent':
                        amount = random.choice([500000, 1000000, 1500000, 2000000, 2500000])  # 5L to 25L
                    else:  # offload
                        amount = random.choice([300000, 500000, 800000, 1200000, 1500000])  # 3L to 15L
                    
                    # Status distribution - more completed for yesterday, more pending for today
                    if day == yesterday:
                        status = random.choice(['completed', 'completed', 'completed', 'dispatched'])
                    else:  # today
                        status = random.choice(['pending', 'pending', 'approved', 'dispatched'])
                    
                    request = CashRequest(
                        branch_id=branch.id,
                        request_date=day,
                        request_type=request_type,
                        amount=float(amount),
                        denomination_details='{"2000": 50, "500": 100, "200": 150, "100": 200}',
                        priority=random.choice(priorities),
                        status=status,
                        remarks=f'Regular {request_type} request for {branch.branch_name}',
                        requested_by=branch.contact_person,
                        approved_by='Currency Chest Manager' if status != 'pending' else None,
                        created_at=datetime.combine(day, datetime.min.time()) + timedelta(hours=random.randint(8, 10)),
                        updated_at=datetime.combine(day, datetime.min.time()) + timedelta(hours=random.randint(10, 16))
                    )
                    sample_requests.append(request)
            
            for request in sample_requests:
                db.session.add(request)
            
            db.session.commit()
            print(f"✅ Added {len(sample_requests)} cash requests successfully!")
            
            # Add sample vehicle movements
            for day_offset in range(7):  # Last 7 days
                movement_date = today - timedelta(days=day_offset)
                if movement_date.weekday() < 6:  # Monday to Saturday
                    route = routes[movement_date.weekday()]  # Assign route based on day
                    
                    # Determine status based on date
                    if day_offset == 0:  # Today
                        status = random.choice(['planned', 'in_transit'])
                        start_time = datetime.combine(movement_date, datetime.min.time()) + timedelta(hours=9)
                        end_time = None if status == 'in_transit' else start_time + timedelta(hours=7)
                    elif day_offset == 1:  # Yesterday
                        status = random.choice(['in_transit', 'completed'])
                        start_time = datetime.combine(movement_date, datetime.min.time()) + timedelta(hours=9)
                        end_time = start_time + timedelta(hours=random.randint(6, 8)) if status == 'completed' else None
                    else:  # Older dates
                        status = 'completed'
                        start_time = datetime.combine(movement_date, datetime.min.time()) + timedelta(hours=9)
                        end_time = start_time + timedelta(hours=random.randint(6, 8))
                    
                    movement = VehicleMovement(
                        route_id=route.id,
                        movement_date=movement_date,
                        start_time=start_time,
                        end_time=end_time,
                        total_cash_sent=float(random.randint(5000000, 15000000)),  # 50L to 1.5Cr
                        total_cash_collected=float(random.randint(2000000, 8000000)),  # 20L to 80L
                        status=status,
                        remarks=f'Route {route.route_name} - {movement_date.strftime("%A")} operations'
                    )
                    db.session.add(movement)
            
            db.session.commit()
            print(f"✅ Added {VehicleMovement.query.count()} vehicle movements successfully!")
            
            # Add sample transaction logs
            requests = CashRequest.query.filter(CashRequest.status.in_(['completed', 'dispatched'])).all()
            for request in requests:
                log = TransactionLog(
                    branch_id=request.branch_id,
                    transaction_type=request.request_type,
                    amount=request.amount,
                    denomination_details=request.denomination_details,
                    transaction_time=request.updated_at or request.created_at,
                    remarks=f'{request.request_type.title()} transaction completed'
                )
                db.session.add(log)
            
            db.session.commit()
            print(f"✅ Added {TransactionLog.query.count()} transaction logs successfully!")
            print("🎉 Database initialization completed with comprehensive sample data!")
    
    # Production-ready configuration
    import os
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    app.run(debug=debug, host='0.0.0.0', port=port)
