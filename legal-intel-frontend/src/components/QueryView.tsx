import React, { useState, useEffect, useMemo } from "react";
import { apiService } from "../services/api";
import { QueryResponse, Document } from "../types";
import { CSVLink } from "react-csv";
import jsPDF from "jspdf";
import "jspdf-autotable";

const QueryView: React.FC = () => {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<QueryResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [suggestions, setSuggestions] = useState<string[]>([]);
  const [filteredSuggestions, setFilteredSuggestions] = useState<string[]>([]);
  const [showSuggestions, setShowSuggestions] = useState(false);
  const [tableSearchQuery, setTableSearchQuery] = useState("");
  const [currentPage, setCurrentPage] = useState(1);
  const rowsPerPage = 5;
  const [showExportMenu, setShowExportMenu] = useState(false);

  useEffect(() => {
    const loadSuggestions = async () => {
      try {
        const response = await apiService.getQuerySuggestions();
        setSuggestions(response.suggestions);
      } catch (err) {
        console.error("Failed to load suggestions:", err);
      }
    };
    loadSuggestions();
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!query.trim()) return;

    setLoading(true);
    setError(null);
    setTableSearchQuery("");
    setCurrentPage(1);

    try {
      const response = await apiService.processQuery(query);
      setResults(response);
    } catch (err) {
      setError("Failed to process query. Please try again.");
      console.error("Query error:", err);
    } finally {
      setLoading(false);
    }
  };

  const formatValue = (value: any): string => {
    if (value === null || value === undefined) return "-";
    if (typeof value === "string") return value;
    return String(value);
  };

  interface HandleInputChangeEvent
    extends React.ChangeEvent<HTMLInputElement> {}

  const handleInputChange = (e: HandleInputChangeEvent): void => {
    const inputValue: string = e.target.value;
    setQuery(inputValue);

    const filtered: string[] = suggestions.filter(
      (suggestion: string): boolean =>
        suggestion.toLowerCase().includes(inputValue.toLowerCase())
    );
    setFilteredSuggestions(filtered);
    setShowSuggestions(inputValue.length > 0 && filtered.length > 0);
  };

  const handleSuggestionClick = (suggestion: string) => {
    setQuery(suggestion);
    setShowSuggestions(false);
  };

  const handleFocus = () => {
    if (query.length > 0) {
      const filtered = suggestions.filter((suggestion) =>
        suggestion.toLowerCase().includes(query.toLowerCase())
      );
      setFilteredSuggestions(filtered);
      setShowSuggestions(filtered.length > 0);
    }
  };

  const handleBlur = () => {
    setTimeout(() => setShowSuggestions(false), 100);
  };

  // Filter table results
  const filteredTableResults = useMemo(() => {
    if (!results || !tableSearchQuery.trim()) return results?.results || [];

    return results.results.filter((document) =>
      results.columns.some((column) =>
        String(document[column])
          .toLowerCase()
          .includes(tableSearchQuery.toLowerCase())
      )
    );
  }, [tableSearchQuery, results]);

  // Pagination calculations
  const totalRows = filteredTableResults.length;
  const totalPages = Math.ceil(totalRows / rowsPerPage);
  const startIndex = (currentPage - 1) * rowsPerPage;
  const endIndex = startIndex + rowsPerPage;
  const paginatedResults = filteredTableResults.slice(startIndex, endIndex);

  const handlePageChange = (page: number) => {
    if (page >= 1 && page <= totalPages) {
      setCurrentPage(page);
    }
  };

  // Prepare CSV data
  const csvData = results
    ? results.results.map((doc) =>
        results.columns.reduce((obj, col) => {
          obj[col] = formatValue(doc[col]);
          return obj;
        }, {} as Record<string, string>)
      )
    : [];

  const csvHeaders = results
    ? results.columns.map((col) => ({
        label: col.replace(/_/g, " ").replace(/\b\w/g, (l) => l.toUpperCase()),
        key: col,
      }))
    : [];

  // Export to PDF
  const exportToPDF = () => {
    if (!results || !results.results.length) return;

    try {
      const doc = new jsPDF();
      const tableColumn = results.columns.map((col) =>
        col.replace(/_/g, " ").replace(/\b\w/g, (l) => l.toUpperCase())
      );
      const tableRows = results.results.map((doc) =>
        results.columns.map((col) => formatValue(doc[col]))
      );

      (doc as any).autoTable({
        head: [tableColumn],
        body: tableRows,
        theme: "striped",
        headStyles: { fillColor: [249, 250, 251], textColor: [107, 114, 128] },
        styles: { textColor: [31, 41, 55], fontSize: 10 },
        margin: { top: 10 },
      });

      doc.save(`query_results_${results.query}.pdf`);
    } catch (err) {
      console.error("PDF export failed:", err);
    }
  };

  return (
    <div className="max-w-6xl mx-auto p-6">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">
          Natural Language Query
        </h1>
        <p className="text-gray-600">
          Ask questions about your legal documents in plain English.
        </p>
      </div>

      <div className="card mb-8">
        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="relative">
            <label
              htmlFor="query"
              className="block text-sm font-medium text-gray-700 mb-2"
            >
              Enter your query
            </label>
            <input
              type="text"
              id="query"
              value={query}
              onChange={handleInputChange}
              onFocus={handleFocus}
              onBlur={handleBlur}
              placeholder="e.g., Show me all NDAs, Find UAE law agreements, Technology contracts..."
              className="Quantitative Proteomics: An Overview input-field w-full"
              disabled={loading}
            />

            {showSuggestions && (
              <ul className="absolute z-10 w-full bg-white border border-gray-300 rounded-md shadow-lg mt-1 max-h-60 overflow-auto">
                {filteredSuggestions.map((suggestion, index) => (
                  <li
                    key={index}
                    onClick={() => handleSuggestionClick(suggestion)}
                    className="px-4 py-2 hover:bg-gray-100 cursor-pointer text-sm text-gray-700"
                  >
                    {suggestion}
                  </li>
                ))}
              </ul>
            )}
          </div>
          <button
            type="submit"
            disabled={loading || !query.trim()}
            className="btn-primary disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {loading ? "Processing..." : "Search"}
          </button>
        </form>

        {suggestions.length > 0 && (
          <div className="mt-6">
            <h3 className="text-sm font-medium text-gray-700 mb-3">
              Try these queries:
            </h3>
            <div className="flex flex-wrap gap-2">
              {suggestions.map((suggestion, index) => (
                <button
                  key={index}
                  onClick={() => handleSuggestionClick(suggestion)}
                  className="px-3 py-1 text-sm bg-gray-100 hover:bg-gray-200 text-gray-700 rounded-full transition-colors"
                >
                  {suggestion}
                </button>
              ))}
            </div>
          </div>
        )}
      </div>

      {loading && (
        <div className="card mb-6">
          <div className="flex items-center space-x-3">
            <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-primary-600"></div>
            <span className="text-gray-700">Processing your query...</span>
          </div>
        </div>
      )}

      {error && (
        <div className="card mb-6 bg-red-50 border border-red-200">
          <div className="flex items-center space-x-2">
            <span className="text-red-600">⚠️</span>
            <span className="text-red-700">{error}</span>
          </div>
        </div>
      )}

      {results && (
        <div className="space-y-6">
          <div className="card">
            <div className="flex items-center justify-between mb-4">
              <div>
                <h2 className="text-xl font-semibold text-gray-900">
                  Query Results
                </h2>
                <p className="text-gray-600 mt-1">
                  "{results.query}" - Found {results.total_count} documents
                </p>
              </div>
              {Object.keys(results.filters_applied).length > 0 && (
                <div className="text-sm text-gray-500">
                  Filters:{" "}
                  {Object.entries(results.filters_applied)
                    .map(([key, value]) => `${key}: ${value}`)
                    .join(", ")}
                </div>
              )}
            </div>
          </div>

          {results.results.length > 0 ? (
            <div className="card">
              <div className="flex items-center justify-between mb-4">
                <input
                  type="text"
                  value={tableSearchQuery}
                  onChange={(e) => {
                    setTableSearchQuery(e.target.value);
                    setCurrentPage(1);
                  }}
                  placeholder="Search results..."
                  className="input-field w-full max-w-md"
                />
                <div className="relative">
                  <button
                    type="button"
                    className={`btn-primary ${
                      !results.results.length
                        ? "opacity-50 cursor-not-allowed"
                        : ""
                    }`}
                    onClick={() => {
                      if (results.results.length) {
                        setShowExportMenu(!showExportMenu);
                      }
                    }}
                    disabled={!results.results.length}
                  >
                    Export
                  </button>
                  <div
                    className={`absolute right-0 mt-2 w-32 bg-white border border-gray-300 rounded-md shadow-lg z-10 ${
                      showExportMenu ? "block" : "hidden"
                    }`}
                  >
                    <CSVLink
                      data={csvData}
                      headers={csvHeaders}
                      filename={`query_results_${results.query}.csv`}
                      className="block w-full px-4 py-2 text-sm text-gray-700 hover:bg-gray-100"
                      onClick={() => setShowExportMenu(false)} // Close menu after selection
                    >
                      Export to CSV
                    </CSVLink>
                    <button
                      onClick={() => {
                        exportToPDF();
                        setShowExportMenu(false); // Close menu after selection
                      }}
                      className="block w-full px-4 py-2 text-sm text-gray-700 hover:bg-gray-100"
                    >
                      Export to PDF
                    </button>
                  </div>
                </div>
              </div>

              <div className="overflow-x-auto">
                <table className="min-w-full divide-y divide-gray-200">
                  <thead className="bg-gray-50">
                    <tr>
                      {results.columns.map((column) => (
                        <th
                          key={column}
                          className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                        >
                          {column
                            .replace(/_/g, " ")
                            .replace(/\b\w/g, (l) => l.toUpperCase())}
                        </th>
                      ))}
                    </tr>
                  </thead>
                  <tbody className="bg-white divide-y divide-gray-200">
                    {paginatedResults.length > 0 ? (
                      paginatedResults.map((document, index) => (
                        <tr
                          key={document.id || index}
                          className="hover:bg-gray-50"
                        >
                          {results.columns.map((column) => (
                            <td
                              key={column}
                              className="px-6 py-4 whitespace-nowrap text-sm text-gray-900"
                            >
                              {column === "filename" ? (
                                <span className="font-medium">
                                  {formatValue(
                                    document[column as keyof Document]
                                  )}
                                </span>
                              ) : (
                                <span>
                                  {formatValue(
                                    document[column as keyof Document]
                                  )}
                                </span>
                              )}
                            </td>
                          ))}
                        </tr>
                      ))
                    ) : (
                      <tr>
                        <td
                          colSpan={results.columns.length}
                          className="px-6 py-4 text-center text-sm text-gray-500"
                        >
                          No matching results found.
                        </td>
                      </tr>
                    )}
                  </tbody>
                </table>
              </div>

              {totalRows > rowsPerPage && (
                <div className="px-6 py-4 flex items-center justify-between">
                  <div className="text-sm text-gray-700">
                    Showing {startIndex + 1} to {Math.min(endIndex, totalRows)}{" "}
                    of {totalRows} entries
                  </div>
                  <div className="flex space-x-2">
                    <button
                      onClick={() => handlePageChange(currentPage - 1)}
                      disabled={currentPage === 1}
                      className="px-3 py-1 border border-gray-300 rounded-md text-sm font-medium text-gray-700 bg-white hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
                    >
                      Previous
                    </button>
                    {Array.from({ length: totalPages }, (_, i) => i + 1).map(
                      (page) => (
                        <button
                          key={page}
                          onClick={() => handlePageChange(page)}
                          className={`px-3 py-1 border border-gray-300 rounded-md text-sm font-medium ${
                            currentPage === page
                              ? "bg-blue-500 text-white"
                              : "bg-white text-gray-700 hover:bg-gray-50"
                          }`}
                        >
                          {page}
                        </button>
                      )
                    )}
                    <button
                      onClick={() => handlePageChange(currentPage + 1)}
                      disabled={currentPage === totalPages}
                      className="px-3 py-1 border border-gray-300 rounded-md text-sm font-medium text-gray-700 bg-white hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
                    >
                      Next
                    </button>
                  </div>
                </div>
              )}
            </div>
          ) : (
            <div className="card text-center py-12">
              <div className="text-6xl text-gray-300 mb-4">🔍</div>
              <h3 className="text-lg font-medium text-gray-900 mb-2">
                No results found
              </h3>
              <p className="text-gray-600">
                Try adjusting your query or check if you have uploaded any
                documents.
              </p>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default QueryView;
