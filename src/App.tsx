import React, { useState } from 'react';
import { Database, Play, Code, Table, AlertCircle, CheckCircle } from 'lucide-react';

interface QueryResult {
  sql: string;
  results: any[];
  columns: string[];
  rowCount: number;
  executionTime: number;
}

function App() {
  const [query, setQuery] = useState('');
  const [result, setResult] = useState<QueryResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Sample data for demonstration
  const sampleQueries = [
    "Show me all employees in the engineering department",
    "Find customers who have made orders over $1000",
    "Get the average salary by department",
    "List products that are out of stock"
  ];

  // Mock NL to SQL conversion (placeholder for actual AI model)
  const convertToSQL = (naturalLanguage: string): string => {
    const nlLower = naturalLanguage.toLowerCase();
    
    if (nlLower.includes('employees') && nlLower.includes('engineering')) {
      return "SELECT * FROM employees WHERE department = 'Engineering';";
    } else if (nlLower.includes('customers') && nlLower.includes('orders') && nlLower.includes('1000')) {
      return "SELECT c.* FROM customers c JOIN orders o ON c.id = o.customer_id WHERE o.total > 1000;";
    } else if (nlLower.includes('average salary') && nlLower.includes('department')) {
      return "SELECT department, AVG(salary) as avg_salary FROM employees GROUP BY department;";
    } else if (nlLower.includes('products') && nlLower.includes('stock')) {
      return "SELECT * FROM products WHERE stock_quantity = 0;";
    } else {
      return `-- Generated SQL for: "${naturalLanguage}"\nSELECT * FROM table_name WHERE condition;`;
    }
  };

  // Mock query execution
  const executeQuery = async (sql: string): Promise<QueryResult> => {
    // Simulate API delay
    await new Promise(resolve => setTimeout(resolve, 1000));
    
    // Mock results based on query type
    if (sql.includes('employees') && sql.includes('Engineering')) {
      return {
        sql,
        columns: ['id', 'name', 'department', 'salary', 'hire_date'],
        results: [
          { id: 1, name: 'John Doe', department: 'Engineering', salary: 85000, hire_date: '2022-01-15' },
          { id: 2, name: 'Jane Smith', department: 'Engineering', salary: 92000, hire_date: '2021-08-22' },
          { id: 3, name: 'Mike Johnson', department: 'Engineering', salary: 78000, hire_date: '2023-03-10' }
        ],
        rowCount: 3,
        executionTime: 0.045
      };
    } else if (sql.includes('AVG(salary)')) {
      return {
        sql,
        columns: ['department', 'avg_salary'],
        results: [
          { department: 'Engineering', avg_salary: 85000 },
          { department: 'Sales', avg_salary: 65000 },
          { department: 'Marketing', avg_salary: 58000 },
          { department: 'HR', avg_salary: 62000 }
        ],
        rowCount: 4,
        executionTime: 0.032
      };
    } else {
      return {
        sql,
        columns: ['id', 'name', 'status'],
        results: [
          { id: 1, name: 'Sample Record 1', status: 'Active' },
          { id: 2, name: 'Sample Record 2', status: 'Inactive' }
        ],
        rowCount: 2,
        executionTime: 0.028
      };
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!query.trim()) return;

    setLoading(true);
    setError(null);
    
    try {
      const sql = convertToSQL(query);
      const queryResult = await executeQuery(sql);
      setResult(queryResult);
    } catch (err) {
      setError('Failed to process query. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const useSampleQuery = (sampleQuery: string) => {
    setQuery(sampleQuery);
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center gap-3">
            <Database className="w-8 h-8 text-blue-600" />
            <h1 className="text-2xl font-bold text-gray-900">NL2SQL Converter</h1>
          </div>
        </div>
      </header>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Query Input Section */}
          <div className="lg:col-span-2">
            <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
              <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
                <Code className="w-5 h-5" />
                Natural Language Query
              </h2>
              
              <form onSubmit={handleSubmit} className="space-y-4">
                <textarea
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  placeholder="Enter your query in plain English (e.g., 'Show me all employees in the engineering department')"
                  className="w-full h-32 px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 resize-none"
                />
                
                <div className="flex gap-3">
                  <button
                    type="submit"
                    disabled={loading || !query.trim()}
                    className="flex items-center gap-2 px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors"
                  >
                    {loading ? (
                      <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                    ) : (
                      <Play className="w-4 h-4" />
                    )}
                    {loading ? 'Processing...' : 'Convert & Execute'}
                  </button>
                  
                  <button
                    type="button"
                    onClick={() => { setQuery(''); setResult(null); setError(null); }}
                    className="px-4 py-2 border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors"
                  >
                    Clear
                  </button>
                </div>
              </form>

              {error && (
                <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg flex items-start gap-3">
                  <AlertCircle className="w-5 h-5 text-red-600 mt-0.5" />
                  <div>
                    <h4 className="text-red-800 font-medium">Error</h4>
                    <p className="text-red-700 text-sm">{error}</p>
                  </div>
                </div>
              )}
            </div>

            {/* Generated SQL Display */}
            {result && (
              <div className="mt-6 bg-white rounded-lg shadow-sm border border-gray-200 p-6">
                <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
                  <CheckCircle className="w-5 h-5 text-green-600" />
                  Generated SQL
                </h3>
                <div className="bg-gray-900 rounded-lg p-4 overflow-x-auto">
                  <pre className="text-green-400 text-sm font-mono">{result.sql}</pre>
                </div>
                <div className="mt-3 flex items-center gap-4 text-sm text-gray-600">
                  <span>Rows: {result.rowCount}</span>
                  <span>Execution time: {result.executionTime}s</span>
                </div>
              </div>
            )}

            {/* Results Table */}
            {result && result.results.length > 0 && (
              <div className="mt-6 bg-white rounded-lg shadow-sm border border-gray-200 overflow-hidden">
                <div className="px-6 py-4 border-b border-gray-200">
                  <h3 className="text-lg font-semibold text-gray-900 flex items-center gap-2">
                    <Table className="w-5 h-5" />
                    Query Results
                  </h3>
                </div>
                <div className="overflow-x-auto">
                  <table className="w-full">
                    <thead className="bg-gray-50">
                      <tr>
                        {result.columns.map((column) => (
                          <th
                            key={column}
                            className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                          >
                            {column}
                          </th>
                        ))}
                      </tr>
                    </thead>
                    <tbody className="bg-white divide-y divide-gray-200">
                      {result.results.map((row, index) => (
                        <tr key={index} className="hover:bg-gray-50">
                          {result.columns.map((column) => (
                            <td
                              key={column}
                              className="px-6 py-4 whitespace-nowrap text-sm text-gray-900"
                            >
                              {row[column]}
                            </td>
                          ))}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}
          </div>

          {/* Sidebar */}
          <div className="space-y-6">
            {/* Sample Queries */}
            <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Sample Queries</h3>
              <div className="space-y-2">
                {sampleQueries.map((sampleQuery, index) => (
                  <button
                    key={index}
                    onClick={() => useSampleQuery(sampleQuery)}
                    className="w-full text-left p-3 rounded-lg border border-gray-200 hover:border-blue-300 hover:bg-blue-50 transition-colors text-sm"
                  >
                    {sampleQuery}
                  </button>
                ))}
              </div>
            </div>

            {/* Database Schema Info */}
            <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Database Schema</h3>
              <div className="space-y-4 text-sm">
                <div>
                  <h4 className="font-medium text-gray-900">employees</h4>
                  <p className="text-gray-600">id, name, department, salary, hire_date</p>
                </div>
                <div>
                  <h4 className="font-medium text-gray-900">customers</h4>
                  <p className="text-gray-600">id, name, email, phone, city</p>
                </div>
                <div>
                  <h4 className="font-medium text-gray-900">orders</h4>
                  <p className="text-gray-600">id, customer_id, total, order_date</p>
                </div>
                <div>
                  <h4 className="font-medium text-gray-900">products</h4>
                  <p className="text-gray-600">id, name, price, stock_quantity, category</p>
                </div>
              </div>
            </div>

            {/* Project Status */}
            <div className="bg-blue-50 border border-blue-200 rounded-lg p-6">
              <h3 className="text-lg font-semibold text-blue-900 mb-2">Project Status</h3>
              <div className="space-y-2 text-sm text-blue-800">
                <div className="flex items-center gap-2">
                  <CheckCircle className="w-4 h-4" />
                  Frontend Interface
                </div>
                <div className="flex items-center gap-2">
                  <CheckCircle className="w-4 h-4" />
                  Basic NL→SQL Mapping
                </div>
                <div className="flex items-center gap-2">
                  <CheckCircle className="w-4 h-4" />
                  Mock Query Execution
                </div>
                <div className="flex items-center gap-2">
                  <CheckCircle className="w-4 h-4" />
                  Results Display
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;