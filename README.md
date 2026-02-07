# Expense Tracker

A comprehensive Django-based web application for managing business finances, tracking expenses and income, and generating insightful financial reports.

## Features

### Core Functionality
- **User Authentication**: Secure registration, login, and profile management
- **Business Management**: Create and manage multiple businesses with detailed information
- **Expense Tracking**: Record and categorize business expenses with payment modes
- **Income Tracking**: Monitor income sources and amounts
- **Dashboard**: Real-time financial overview showing total income, expenses, and profit
- **Financial Reports**: 
  - Summary reports with transaction statistics
  - Monthly breakdown of income and expenses
  - Average transaction calculations

### Key Capabilities
- Multi-business support per user
- Date-based transaction filtering
- Category-based expense organization
- Detailed transaction descriptions
- Responsive user interface

## Project Structure

```
expense_tracker/
├── accounts/              # User authentication and profile management
├── business/              # Business entity management
├── dashboard/             # Main dashboard and overview
├── expense/               # Expense tracking module
├── income/                # Income tracking module
├── reports/               # Financial reporting and analytics
├── expense_tracker/       # Django project settings and configuration
├── static/                # Static files (CSS, JavaScript, images)
│   ├── css/
│   ├── js/
│   └── images/
├── templates/             # HTML templates
│   ├── accounts/
│   ├── business/
│   ├── dashboard/
│   ├── expense/
│   ├── income/
│   ├── reports/
│   └── base.html
├── db.sqlite3             # SQLite database (development)
└── manage.py              # Django management script
```

## Technology Stack

- **Backend**: Django 4.2
- **Database**: SQLite (development) - easily configurable for PostgreSQL/MySQL in production
- **Frontend**: HTML, CSS, JavaScript
- **Python Version**: Python 3.x

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd expense_tracker
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install django
   ```

4. **Configure the database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser** (for admin access)
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect static files** (for production)
   ```bash
   python manage.py collectstatic
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Open your browser and navigate to `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## Usage

### Getting Started

1. **Register an Account**: Create a new user account on the registration page
2. **Create a Business**: Add your business details including name, type, and contact information
3. **Track Transactions**:
   - Add expenses with categories, amounts, payment modes, and descriptions
   - Record income from various sources
4. **View Dashboard**: Monitor your financial overview with real-time calculations
5. **Generate Reports**: Access summary and monthly reports for deeper insights

### Key Models

#### Business
- User-linked business entities
- Fields: business_name, owner_name, business_type, address, contact_number
- Supports multi-tenancy (multiple businesses per user)

#### Expense
- Tracks business expenses
- Fields: date, category, amount, payment_mode, description
- Linked to business entity

#### Income
- Monitors income sources
- Fields: date, source, amount, description
- Linked to business entity

## Configuration

### Settings
The main configuration file is located at `expense_tracker/settings.py`. Key settings include:

- **SECRET_KEY**: Change this in production (currently set to development key)
- **DEBUG**: Set to `False` in production
- **ALLOWED_HOSTS**: Add your domain names for production
- **DATABASES**: Currently using SQLite, can be changed to PostgreSQL/MySQL
- **LOGIN_URL**: Set to 'login'
- **LOGIN_REDIRECT_URL**: Redirects to 'dashboard' after login

### Security Recommendations for Production

1. Generate a new `SECRET_KEY` and keep it secure
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS` with your domain
4. Use environment variables for sensitive data
5. Configure a production database (PostgreSQL recommended)
6. Set up HTTPS
7. Configure proper static file serving
8. Implement CSRF protection (already included)
9. Add session security middleware

## URL Structure

- `/` - Home/Login page
- `/register/` - User registration
- `/login/` - User login
- `/logout/` - User logout
- `/profile/` - User profile management
- `/dashboard/` - Main dashboard
- `/business/` - Business management
- `/business/add/` - Add new business
- `/expense/` - Expense list
- `/expense/add/` - Add new expense
- `/income/` - Income list
- `/income/add/` - Add new income
- `/reports/summary/` - Summary report
- `/reports/monthly/` - Monthly report
- `/admin/` - Django admin panel

## Database Schema

### User (Django built-in)
- Authentication and user management

### Business
- id (Primary Key)
- user (Foreign Key to User)
- business_name
- owner_name
- business_type
- address
- contact_number
- created_at
- updated_at

### Expense
- id (Primary Key)
- business (Foreign Key to Business)
- date
- category
- amount (Decimal)
- payment_mode
- description
- created_at

### Income
- id (Primary Key)
- business (Foreign Key to Business)
- date
- source
- amount (Decimal)
- description
- created_at

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Running the Development Server
```bash
python manage.py runserver
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/YourFeature`)
3. Commit your changes (`git commit -m 'Add some feature'`)
4. Push to the branch (`git push origin feature/YourFeature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For issues, questions, or contributions, please open an issue in the repository.

## Future Enhancements

Potential features for future development:
- Data visualization with charts and graphs
- Export reports to PDF/Excel
- Budget planning and forecasting
- Multi-currency support
- Receipt upload and attachment
- Email notifications for financial milestones
- Mobile app integration
- API for third-party integrations
- Advanced filtering and search capabilities
- Tax calculation and reporting

## Acknowledgments

Built with Django framework and designed for small to medium-sized business financial management.