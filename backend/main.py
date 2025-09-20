from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import asyncio
import logging
from datetime import datetime
import os

# Database imports
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, Float, DateTime, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.exc import SQLAlchemyError

# AI/ML imports (placeholder for actual implementation)
# from transformers import T5ForConditionalGeneration, T5Tokenizer
# import torch

app = FastAPI(
    title="NL2SQL API",
    description="Natural Language to SQL Conversion API",
    version="0.1.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/nl2sql_db")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Pydantic models
class NLQueryRequest(BaseModel):
    query: str
    schema_context: Optional[str] = None

class SQLResponse(BaseModel):
    sql: str
    confidence: float
    explanation: str

class QueryExecutionRequest(BaseModel):
    sql: str

class QueryResult(BaseModel):
    columns: List[str]
    rows: List[Dict[str, Any]]
    row_count: int
    execution_time: float

class NL2SQLResponse(BaseModel):
    original_query: str
    generated_sql: str
    results: QueryResult
    confidence: float
    execution_time: float

# Database Models (SQLAlchemy)
class Employee(Base):
    __tablename__ = "employees"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    department = Column(String(50), nullable=False)
    salary = Column(Float, nullable=False)
    hire_date = Column(DateTime, nullable=False)

class Customer(Base):
    __tablename__ = "customers"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    phone = Column(String(20))
    city = Column(String(50))

class Order(Base):
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, nullable=False)
    total = Column(Float, nullable=False)
    order_date = Column(DateTime, nullable=False)

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    stock_quantity = Column(Integer, nullable=False)
    category = Column(String(50), nullable=False)

# AI Model placeholder (for actual implementation)
class NL2SQLConverter:
    def __init__(self):
        # Initialize T5 model for text-to-SQL conversion
        # self.model = T5ForConditionalGeneration.from_pretrained("t5-small")
        # self.tokenizer = T5Tokenizer.from_pretrained("t5-small")
        
        # For now, use rule-based mapping
        self.query_patterns = {
            'employees_by_department': {
                'keywords': ['employees', 'department'],
                'sql_template': "SELECT * FROM employees WHERE department = '{department}'"
            },
            'customer_orders': {
                'keywords': ['customers', 'orders'],
                'sql_template': "SELECT c.*, o.* FROM customers c JOIN orders o ON c.id = o.customer_id"
            },
            'average_salary': {
                'keywords': ['average', 'salary', 'department'],
                'sql_template': "SELECT department, AVG(salary) as avg_salary FROM employees GROUP BY department"
            },
            'out_of_stock': {
                'keywords': ['products', 'stock', 'out'],
                'sql_template': "SELECT * FROM products WHERE stock_quantity = 0"
            }
        }
    
    def convert_to_sql(self, natural_query: str) -> tuple[str, float]:
        """Convert natural language to SQL query"""
        query_lower = natural_query.lower()
        
        # Simple pattern matching (replace with actual T5 model inference)
        for pattern_name, pattern_info in self.query_patterns.items():
            if all(keyword in query_lower for keyword in pattern_info['keywords']):
                sql = pattern_info['sql_template']
                
                # Extract parameters if needed
                if 'engineering' in query_lower:
                    sql = sql.format(department='Engineering')
                elif 'sales' in query_lower:
                    sql = sql.format(department='Sales')
                
                return sql, 0.85  # Mock confidence score
        
        # Default fallback
        return f"-- Generated SQL for: {natural_query}\nSELECT * FROM table_name WHERE condition;", 0.3

# Initialize converter
nl2sql_converter = NL2SQLConverter()

# Database helper functions
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

async def execute_sql_query(sql: str, db: Session) -> QueryResult:
    """Execute SQL query and return formatted results"""
    start_time = datetime.now()
    
    try:
        result = db.execute(text(sql))
        rows = result.fetchall()
        columns = list(result.keys()) if rows else []
        
        # Convert rows to list of dictionaries
        formatted_rows = [dict(zip(columns, row)) for row in rows]
        
        execution_time = (datetime.now() - start_time).total_seconds()
        
        return QueryResult(
            columns=columns,
            rows=formatted_rows,
            row_count=len(formatted_rows),
            execution_time=execution_time
        )
    
    except SQLAlchemyError as e:
        raise HTTPException(status_code=400, detail=f"SQL execution error: {str(e)}")

# API Endpoints
@app.get("/")
async def root():
    return {"message": "NL2SQL API is running", "version": "0.1.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now()}

@app.post("/convert", response_model=SQLResponse)
async def convert_nl_to_sql(request: NLQueryRequest):
    """Convert natural language query to SQL"""
    try:
        sql, confidence = nl2sql_converter.convert_to_sql(request.query)
        
        return SQLResponse(
            sql=sql,
            confidence=confidence,
            explanation=f"Converted natural language query to SQL with {confidence:.2%} confidence"
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Conversion error: {str(e)}")

@app.post("/execute", response_model=QueryResult)
async def execute_query(request: QueryExecutionRequest, db: Session = Depends(get_db)):
    """Execute SQL query and return results"""
    try:
        return await execute_sql_query(request.sql, db)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Execution error: {str(e)}")

@app.post("/nl2sql", response_model=NL2SQLResponse)
async def process_nl_query(request: NLQueryRequest, db: Session = Depends(get_db)):
    """Complete pipeline: NL -> SQL -> Execute -> Results"""
    start_time = datetime.now()
    
    try:
        # Step 1: Convert NL to SQL
        sql, confidence = nl2sql_converter.convert_to_sql(request.query)
        
        # Step 2: Execute SQL
        results = await execute_sql_query(sql, db)
        
        total_execution_time = (datetime.now() - start_time).total_seconds()
        
        return NL2SQLResponse(
            original_query=request.query,
            generated_sql=sql,
            results=results,
            confidence=confidence,
            execution_time=total_execution_time
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Pipeline error: {str(e)}")

@app.get("/schema")
async def get_database_schema(db: Session = Depends(get_db)):
    """Get database schema information"""
    try:
        # Get table information
        tables_query = """
        SELECT table_name, column_name, data_type, is_nullable
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position;
        """
        
        result = db.execute(text(tables_query))
        schema_info = {}
        
        for row in result:
            table_name = row[0]
            if table_name not in schema_info:
                schema_info[table_name] = []
            
            schema_info[table_name].append({
                'column_name': row[1],
                'data_type': row[2],
                'is_nullable': row[3]
            })
        
        return {"schema": schema_info}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Schema error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)