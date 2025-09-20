# NL2SQL Converter - Natural Language to SQL Query System

A full-stack application that converts natural language queries into SQL statements and executes them against a PostgreSQL database.

## 🎯 Project Overview

This project demonstrates a complete pipeline for Natural Language to SQL conversion:
- **Frontend**: React-based user interface for query input and results display
- **Backend**: FastAPI server with NL→SQL conversion and query execution
- **Database**: PostgreSQL with sample business data
- **AI/ML**: Rule-based pattern matching (expandable to ML models)

## 🏗 Architecture

```
┌─────────────┐    HTTP/REST    ┌─────────────┐    SQL    ┌─────────────┐
│   React     │ ──────────────► │   FastAPI   │ ────────► │ PostgreSQL  │
│  Frontend   │ ◄────────────── │   Backend   │ ◄──────── │  Database   │
└─────────────┘    JSON Data    └─────────────┘  Results  └─────────────┘
```

## 🚀 Features

### Core Functionality
- Natural language query input with real-time processing
- SQL generation using pattern matching (extensible to ML models)
- Query execution with result visualization
- Database schema exploration
- Query history and sample queries

### Technical Features
- RESTful API design with FastAPI
- Responsive React frontend with TailwindCSS
- PostgreSQL database with sample business data
- Docker containerization for easy deployment
- Comprehensive error handling and validation

## 📂 Project Structure

```
nl2sql-converter/
├── src/                          # React frontend
│   ├── App.tsx                   # Main React component
│   ├── index.css                 # Tailwind CSS styles
│   └── main.tsx                  # React entry point
├── backend/                      # FastAPI backend
│   ├── main.py                   # FastAPI application
│   ├── models/                   
│   │   └── nl2sql_model.py       # NL2SQL conversion logic
│   ├── database/
│   │   ├── schema.sql            # Database schema
│   │   └── sample_data.sql       # Sample data
│   ├── config.py                 # Configuration settings
│   ├── requirements.txt          # Python dependencies
│   └── Dockerfile                # Backend container
├── docker-compose.yml            # Multi-container setup
├── Dockerfile.frontend           # Frontend container
└── README.md                     # Project documentation
```

## 🛠 Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | React 18 + TypeScript + TailwindCSS |
| Backend | FastAPI + Python 3.11 |
| Database | PostgreSQL 15 |
| AI/ML | Pattern matching (extensible to Transformers) |
| ORM | SQLAlchemy |
| Containerization | Docker + Docker Compose |
| Icons | Lucide React |

## 📋 Database Schema

The system includes four main tables:

- **employees**: Staff information (id, name, department, salary, hire_date)
- **customers**: Customer data (id, name, email, phone, city, state)
- **products**: Product catalog (id, name, price, stock_quantity, category)
- **orders**: Order records (id, customer_id, total, order_date, status)

## 🔧 Setup & Installation

### Using Docker (Recommended)

1. **Clone and start services:**
   ```bash
   docker-compose up -d
   ```

2. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Manual Setup

1. **Database Setup:**
   ```bash
   # Start PostgreSQL
   createdb nl2sql_db
   psql nl2sql_db < backend/database/schema.sql
   psql nl2sql_db < backend/database/sample_data.sql
   ```

2. **Backend Setup:**
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

3. **Frontend Setup:**
   ```bash
   npm install
   npm run dev
   ```

## 💡 Usage Examples

### Sample Queries
- "Show me all employees in the engineering department"
- "Find customers who have made orders over $1000"
- "Get the average salary by department"
- "List products that are out of stock"

### API Endpoints

| Endpoint | Method | Description |
|----------|---------|-------------|
| `/nl2sql` | POST | Complete NL→SQL→Results pipeline |
| `/convert` | POST | Convert NL to SQL only |
| `/execute` | POST | Execute SQL query |
| `/schema` | GET | Get database schema |
| `/health` | GET | Health check |

## 🧪 Current Implementation

### Rule-Based NL2SQL Conversion
The current implementation uses pattern matching for NL2SQL conversion:

```python
# Example pattern
{
    'keywords': ['employees', 'engineering'],
    'sql_template': "SELECT * FROM employees WHERE department = 'Engineering'",
    'confidence': 0.95
}
```

### Extensibility to ML Models
The architecture is designed to easily integrate ML models:

```python
# Future ML integration
from transformers import T5ForConditionalGeneration, T5Tokenizer

model = T5ForConditionalGeneration.from_pretrained("t5-small")
tokenizer = T5Tokenizer.from_pretrained("t5-small")
```

## 🔒 Security Features

- SQL injection prevention through parameterized queries
- Read-only query execution (no DROP/DELETE/UPDATE)
- Input validation and sanitization
- CORS protection
- Database connection pooling

## 🎯 Midsem Scope

This implementation focuses on demonstrating:
- ✅ Complete end-to-end pipeline
- ✅ Clean, maintainable code structure
- ✅ Professional UI/UX design
- ✅ Docker containerization
- ✅ Comprehensive documentation
- ✅ Sample data and queries
- ✅ Error handling and validation

## 🚀 Future Enhancements

- Integrate actual ML models (T5, BERT, etc.)
- Add query optimization
- Implement user authentication
- Add query caching
- Support for complex JOIN operations
- Voice input capability
- Query performance analytics

## 📝 Development Notes

### Code Organization
- Modular component structure
- Separation of concerns
- Type safety with TypeScript
- Comprehensive error handling

### Database Design
- Normalized schema with proper relationships
- Indexed columns for query performance
- Sample data representing realistic business scenarios

### API Design
- RESTful endpoints
- Clear request/response models
- Comprehensive documentation with FastAPI

## 🤝 Contributing

This is a midsem project template. For production use:
1. Replace rule-based conversion with ML models
2. Add comprehensive testing suite
3. Implement proper authentication
4. Add monitoring and logging
5. Optimize database queries

## 📄 License

MIT License - Feel free to use for educational purposes.