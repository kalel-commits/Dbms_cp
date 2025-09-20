"""
NL2SQL Model Implementation
This module handles the conversion of natural language to SQL queries
"""

from typing import Dict, Tuple, List, Optional
import re
import logging
from dataclasses import dataclass

# Placeholder for actual ML model imports
# from transformers import T5ForConditionalGeneration, T5Tokenizer
# import torch

@dataclass
class QueryPattern:
    name: str
    keywords: List[str]
    sql_template: str
    confidence: float

class NL2SQLModel:
    """
    Natural Language to SQL conversion model
    
    This is a simplified version for the midsem demo.
    In production, this would use a trained T5 model or similar.
    """
    
    def __init__(self, model_name: str = "t5-small"):
        self.model_name = model_name
        self.logger = logging.getLogger(__name__)
        
        # Initialize patterns for rule-based conversion
        self.patterns = self._initialize_patterns()
        
        # TODO: Initialize actual ML model
        # self.model = T5ForConditionalGeneration.from_pretrained(model_name)
        # self.tokenizer = T5Tokenizer.from_pretrained(model_name)
    
    def _initialize_patterns(self) -> List[QueryPattern]:
        """Initialize predefined query patterns for rule-based conversion"""
        return [
            QueryPattern(
                name="employees_by_department",
                keywords=["employees", "department"],
                sql_template="SELECT * FROM employees WHERE department ILIKE '%{department}%'",
                confidence=0.9
            ),
            QueryPattern(
                name="employees_by_department_specific",
                keywords=["employees", "engineering"],
                sql_template="SELECT * FROM employees WHERE department = 'Engineering'",
                confidence=0.95
            ),
            QueryPattern(
                name="employees_by_department_sales",
                keywords=["employees", "sales"],
                sql_template="SELECT * FROM employees WHERE department = 'Sales'",
                confidence=0.95
            ),
            QueryPattern(
                name="customer_orders_high_value",
                keywords=["customers", "orders", "1000"],
                sql_template="""
                SELECT c.*, o.total, o.order_date 
                FROM customers c 
                JOIN orders o ON c.id = o.customer_id 
                WHERE o.total > 1000
                ORDER BY o.total DESC
                """,
                confidence=0.85
            ),
            QueryPattern(
                name="average_salary_by_department",
                keywords=["average", "salary", "department"],
                sql_template="""
                SELECT department, 
                       AVG(salary) as avg_salary,
                       COUNT(*) as employee_count
                FROM employees 
                GROUP BY department 
                ORDER BY avg_salary DESC
                """,
                confidence=0.9
            ),
            QueryPattern(
                name="out_of_stock_products",
                keywords=["products", "stock", "out"],
                sql_template="SELECT * FROM products WHERE stock_quantity = 0",
                confidence=0.9
            ),
            QueryPattern(
                name="products_out_of_stock",
                keywords=["products", "out", "stock"],
                sql_template="SELECT name, category, stock_quantity FROM products WHERE stock_quantity = 0",
                confidence=0.9
            ),
            QueryPattern(
                name="top_customers_by_orders",
                keywords=["top", "customers", "orders"],
                sql_template="""
                SELECT c.name, c.email, 
                       COUNT(o.id) as order_count,
                       SUM(o.total) as total_spent
                FROM customers c
                JOIN orders o ON c.id = o.customer_id
                GROUP BY c.id, c.name, c.email
                ORDER BY total_spent DESC
                LIMIT 10
                """,
                confidence=0.85
            ),
            QueryPattern(
                name="recent_orders",
                keywords=["recent", "orders"],
                sql_template="""
                SELECT o.id, c.name as customer_name, o.total, o.order_date, o.status
                FROM orders o
                JOIN customers c ON o.customer_id = c.id
                WHERE o.order_date >= CURRENT_DATE - INTERVAL '30 days'
                ORDER BY o.order_date DESC
                """,
                confidence=0.8
            ),
            QueryPattern(
                name="products_by_category",
                keywords=["products", "category"],
                sql_template="SELECT * FROM products WHERE category ILIKE '%{category}%' ORDER BY name",
                confidence=0.8
            )
        ]
    
    def preprocess_query(self, query: str) -> str:
        """Preprocess the natural language query"""
        # Convert to lowercase and remove extra whitespace
        query = query.lower().strip()
        
        # Remove punctuation
        query = re.sub(r'[^\w\s]', ' ', query)
        
        # Normalize whitespace
        query = ' '.join(query.split())
        
        return query
    
    def extract_entities(self, query: str) -> Dict[str, List[str]]:
        """Extract entities from the query"""
        entities = {
            'departments': [],
            'categories': [],
            'numbers': [],
            'dates': []
        }
        
        # Extract department names
        departments = ['engineering', 'sales', 'marketing', 'hr']
        for dept in departments:
            if dept in query:
                entities['departments'].append(dept.title())
        
        # Extract product categories
        categories = ['electronics', 'furniture', 'appliances', 'accessories', 'stationery']
        for category in categories:
            if category in query:
                entities['categories'].append(category.title())
        
        # Extract numbers
        numbers = re.findall(r'\b\d+\b', query)
        entities['numbers'] = numbers
        
        return entities
    
    def match_pattern(self, query: str, entities: Dict[str, List[str]]) -> Tuple[Optional[QueryPattern], Dict]:
        """Match query against predefined patterns"""
        processed_query = self.preprocess_query(query)
        
        best_match = None
        best_score = 0
        template_vars = {}
        
        for pattern in self.patterns:
            # Calculate match score
            matches = sum(1 for keyword in pattern.keywords if keyword in processed_query)
            score = matches / len(pattern.keywords)
            
            if score > best_score and score >= 0.5:  # At least 50% keyword match
                best_match = pattern
                best_score = score
                
                # Extract template variables
                if 'department' in pattern.sql_template and entities['departments']:
                    template_vars['department'] = entities['departments'][0]
                elif 'engineering' in processed_query:
                    template_vars['department'] = 'Engineering'
                elif 'sales' in processed_query:
                    template_vars['department'] = 'Sales'
                elif 'marketing' in processed_query:
                    template_vars['department'] = 'Marketing'
                elif 'hr' in processed_query:
                    template_vars['department'] = 'HR'
                
                if 'category' in pattern.sql_template and entities['categories']:
                    template_vars['category'] = entities['categories'][0]
        
        return best_match, template_vars
    
    def generate_sql(self, query: str) -> Tuple[str, float]:
        """
        Generate SQL from natural language query
        
        Args:
            query: Natural language query string
            
        Returns:
            Tuple of (SQL string, confidence score)
        """
        try:
            # Preprocess query
            processed_query = self.preprocess_query(query)
            
            # Extract entities
            entities = self.extract_entities(processed_query)
            
            # Try pattern matching first
            pattern, template_vars = self.match_pattern(query, entities)
            
            if pattern:
                sql = pattern.sql_template
                
                # Fill in template variables
                for var, value in template_vars.items():
                    sql = sql.replace(f'{{{var}}}', str(value))
                
                # Clean up SQL formatting
                sql = ' '.join(sql.split())
                sql = sql.strip()
                
                return sql, pattern.confidence * 0.9  # Slight confidence reduction
            
            # Fallback for unmatched queries
            else:
                fallback_sql = f"""
                -- Generated SQL for: "{query}"
                -- Please review and modify as needed
                SELECT * FROM table_name 
                WHERE condition = 'value'
                LIMIT 10;
                """.strip()
                
                return fallback_sql, 0.3
        
        except Exception as e:
            self.logger.error(f"Error generating SQL: {str(e)}")
            
            error_sql = f"""
            -- Error processing query: "{query}"
            -- Error: {str(e)}
            SELECT 'Error in query processing' as error_message;
            """
            
            return error_sql, 0.1
    
    def validate_sql(self, sql: str) -> Tuple[bool, str]:
        """
        Basic SQL validation
        
        Args:
            sql: SQL query string
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        # Basic checks
        sql_upper = sql.upper().strip()
        
        # Check for dangerous operations
        dangerous_keywords = ['DROP', 'DELETE', 'UPDATE', 'ALTER', 'CREATE', 'TRUNCATE']
        for keyword in dangerous_keywords:
            if keyword in sql_upper:
                return False, f"Dangerous operation detected: {keyword}"
        
        # Check for basic SQL structure
        if not any(keyword in sql_upper for keyword in ['SELECT', 'SHOW', 'DESCRIBE', 'EXPLAIN']):
            return False, "Query must be a SELECT statement"
        
        return True, ""

# Global instance
nl2sql_model = NL2SQLModel()