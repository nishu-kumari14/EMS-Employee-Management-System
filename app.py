from flask import Flask, render_template, request, redirect, url_for, jsonify, flash
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, DecimalField, SelectField, IntegerField
from wtforms.validators import DataRequired, Email, NumberRange, Length
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///employees.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Employee Model
class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    role = db.Column(db.String(80), nullable=False)
    salary = db.Column(db.Float, nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'salary': self.salary
        }

    def __repr__(self):
        return f'<Employee {self.name}>'

# Employee Form for validation
class EmployeeForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    role = SelectField('Role', choices=[
        ('Developer', 'Developer'),
        ('Manager', 'Manager'),
        ('Designer', 'Designer'),
        ('Analyst', 'Analyst'),
        ('Tester', 'Tester'),
        ('HR', 'HR'),
        ('Admin', 'Admin')
    ], validators=[DataRequired()])
    salary = DecimalField('Salary', validators=[DataRequired(), NumberRange(min=0)])

# Web Routes

@app.route('/')
def index():
    """Home page with list of all employees"""
    employees = Employee.query.all()
    return render_template('index.html', employees=employees)

@app.route('/add', methods=['GET', 'POST'])
def add_employee():
    """Add new employee page"""
    form = EmployeeForm()
    if form.validate_on_submit():
        try:
            # Check if email already exists
            existing_employee = Employee.query.filter_by(email=form.email.data).first()
            if existing_employee:
                flash('Email already exists!', 'error')
                return render_template('add_employee.html', form=form)
            
            employee = Employee(
                name=form.name.data,
                email=form.email.data,
                role=form.role.data,
                salary=float(form.salary.data)
            )
            db.session.add(employee)
            db.session.commit()
            flash('Employee added successfully!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'Error adding employee: {str(e)}', 'error')
            db.session.rollback()
    
    return render_template('add_employee.html', form=form)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_employee(id):
    """Edit employee page"""
    employee = Employee.query.get_or_404(id)
    form = EmployeeForm(obj=employee)
    
    if form.validate_on_submit():
        try:
            # Check if email already exists for another employee
            existing_employee = Employee.query.filter_by(email=form.email.data).first()
            if existing_employee and existing_employee.id != id:
                flash('Email already exists!', 'error')
                return render_template('edit_employee.html', form=form, employee=employee)
            
            employee.name = form.name.data
            employee.email = form.email.data
            employee.role = form.role.data
            employee.salary = float(form.salary.data)
            db.session.commit()
            flash('Employee updated successfully!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'Error updating employee: {str(e)}', 'error')
            db.session.rollback()
    
    return render_template('edit_employee.html', form=form, employee=employee)

@app.route('/delete/<int:id>')
def delete_employee(id):
    """Delete employee"""
    try:
        employee = Employee.query.get_or_404(id)
        db.session.delete(employee)
        db.session.commit()
        flash('Employee deleted successfully!', 'success')
    except Exception as e:
        flash(f'Error deleting employee: {str(e)}', 'error')
        db.session.rollback()
    
    return redirect(url_for('index'))

# REST API Endpoints

@app.route('/api/employees', methods=['GET'])
def api_get_employees():
    """GET all employees"""
    try:
        employees = Employee.query.all()
        return jsonify({
            'success': True,
            'employees': [emp.to_dict() for emp in employees]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/employees/<int:id>', methods=['GET'])
def api_get_employee(id):
    """GET specific employee"""
    try:
        employee = Employee.query.get_or_404(id)
        return jsonify({
            'success': True,
            'employee': employee.to_dict()
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 404

@app.route('/api/employees', methods=['POST'])
def api_create_employee():
    """POST create new employee"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'email', 'role', 'salary']
        for field in required_fields:
            if field not in data:
                return jsonify({'success': False, 'error': f'Missing field: {field}'}), 400
        
        # Validate email format
        if '@' not in data['email']:
            return jsonify({'success': False, 'error': 'Invalid email format'}), 400
        
        # Check if email already exists
        existing_employee = Employee.query.filter_by(email=data['email']).first()
        if existing_employee:
            return jsonify({'success': False, 'error': 'Email already exists'}), 400
        
        # Validate salary
        try:
            salary = float(data['salary'])
            if salary < 0:
                return jsonify({'success': False, 'error': 'Salary must be positive'}), 400
        except ValueError:
            return jsonify({'success': False, 'error': 'Invalid salary format'}), 400
        
        employee = Employee(
            name=data['name'],
            email=data['email'],
            role=data['role'],
            salary=salary
        )
        db.session.add(employee)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'employee': employee.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/employees/<int:id>', methods=['PUT'])
def api_update_employee(id):
    """PUT update employee"""
    try:
        employee = Employee.query.get_or_404(id)
        data = request.get_json()
        
        # Validate email if provided
        if 'email' in data:
            if '@' not in data['email']:
                return jsonify({'success': False, 'error': 'Invalid email format'}), 400
            
            # Check if email already exists for another employee
            existing_employee = Employee.query.filter_by(email=data['email']).first()
            if existing_employee and existing_employee.id != id:
                return jsonify({'success': False, 'error': 'Email already exists'}), 400
        
        # Validate salary if provided
        if 'salary' in data:
            try:
                salary = float(data['salary'])
                if salary < 0:
                    return jsonify({'success': False, 'error': 'Salary must be positive'}), 400
            except ValueError:
                return jsonify({'success': False, 'error': 'Invalid salary format'}), 400
        
        # Update fields
        if 'name' in data:
            employee.name = data['name']
        if 'email' in data:
            employee.email = data['email']
        if 'role' in data:
            employee.role = data['role']
        if 'salary' in data:
            employee.salary = float(data['salary'])
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'employee': employee.to_dict()
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/employees/<int:id>', methods=['DELETE'])
def api_delete_employee(id):
    """DELETE employee"""
    try:
        employee = Employee.query.get_or_404(id)
        db.session.delete(employee)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Employee deleted successfully'
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'success': False, 'error': 'Resource not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return jsonify({'success': False, 'error': 'Internal server error'}), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
