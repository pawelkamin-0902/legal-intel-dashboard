import React, { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { apiService } from '../services/api';
import { UploadResult } from '../types';

const UploadPage: React.FC = () => {
  const [uploading, setUploading] = useState(false);
  const [results, setResults] = useState<UploadResult[]>([]);
  const [error, setError] = useState<string | null>(null);

  const onDrop = useCallback(async (acceptedFiles: File[]) => {
    if (acceptedFiles.length === 0) return;

    setUploading(true);
    setError(null);
    setResults([]);

    try {
      const response = await apiService.uploadDocuments(acceptedFiles);
      setResults(response.results);
    } catch (err) {
      setError('Failed to upload documents. Please try again.');
      console.error('Upload error:', err);
    } finally {
      setUploading(false);
    }
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
      'application/msword': ['.doc']
    },
    multiple: true
  });

  const successfulUploads = results.filter(r => r.status === 'success');
  const failedUploads = results.filter(r => r.status === 'error');

  return (
    <div className="max-w-4xl mx-auto p-6">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Document Upload</h1>
        <p className="text-gray-600">
          Upload your legal documents to extract metadata and enable intelligent querying.
        </p>
      </div>

      {/* Upload Area */}
      <div className="card mb-8">
        <div
          {...getRootProps()}
          className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors ${
            isDragActive
              ? 'border-primary-500 bg-primary-50'
              : 'border-gray-300 hover:border-primary-400'
          }`}
        >
          <input {...getInputProps()} />
          <div className="space-y-4">
            <div className="text-6xl text-gray-400">📄</div>
            {isDragActive ? (
              <p className="text-lg text-primary-600">Drop the files here...</p>
            ) : (
              <div>
                <p className="text-lg text-gray-600 mb-2">
                  Drag & drop files here, or click to select
                </p>
                <p className="text-sm text-gray-500">
                  Supports PDF, DOCX, and DOC files
                </p>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Upload Progress */}
      {uploading && (
        <div className="card mb-6">
          <div className="flex items-center space-x-3">
            <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-primary-600"></div>
            <span className="text-gray-700">Processing documents...</span>
          </div>
        </div>
      )}

      {/* Error Message */}
      {error && (
        <div className="card mb-6 bg-red-50 border border-red-200">
          <div className="flex items-center space-x-2">
            <span className="text-red-600">⚠️</span>
            <span className="text-red-700">{error}</span>
          </div>
        </div>
      )}

      {/* Results */}
      {results.length > 0 && (
        <div className="space-y-6">
          {/* Summary */}
          <div className="card">
            <h2 className="text-xl font-semibold mb-4">Upload Summary</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div className="text-center p-4 bg-green-50 rounded-lg">
                <div className="text-2xl font-bold text-green-600">{successfulUploads.length}</div>
                <div className="text-sm text-green-700">Successful</div>
              </div>
              <div className="text-center p-4 bg-red-50 rounded-lg">
                <div className="text-2xl font-bold text-red-600">{failedUploads.length}</div>
                <div className="text-sm text-red-700">Failed</div>
              </div>
              <div className="text-center p-4 bg-blue-50 rounded-lg">
                <div className="text-2xl font-bold text-blue-600">{results.length}</div>
                <div className="text-sm text-blue-700">Total</div>
              </div>
            </div>
          </div>

          {/* Successful Uploads */}
          {successfulUploads.length > 0 && (
            <div className="card">
              <h3 className="text-lg font-semibold mb-4 text-green-700">
                ✅ Successfully Processed ({successfulUploads.length})
              </h3>
              <div className="space-y-3">
                {successfulUploads.map((result, index) => (
                  <div key={index} className="flex items-center justify-between p-3 bg-green-50 rounded-lg">
                    <div>
                      <div className="font-medium text-gray-900">{result.filename}</div>
                      {result.metadata && (
                        <div className="text-sm text-gray-600 mt-1">
                          {result.metadata.agreement_type && (
                            <span className="inline-block bg-blue-100 text-blue-800 px-2 py-1 rounded mr-2">
                              {result.metadata.agreement_type}
                            </span>
                          )}
                          {result.metadata.governing_law && (
                            <span className="inline-block bg-purple-100 text-purple-800 px-2 py-1 rounded mr-2">
                              {result.metadata.governing_law}
                            </span>
                          )}
                          {result.metadata.industry && (
                            <span className="inline-block bg-green-100 text-green-800 px-2 py-1 rounded">
                              {result.metadata.industry}
                            </span>
                          )}
                        </div>
                      )}
                    </div>
                    <div className="text-sm text-gray-500">ID: {result.id}</div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Failed Uploads */}
          {failedUploads.length > 0 && (
            <div className="card">
              <h3 className="text-lg font-semibold mb-4 text-red-700">
                ❌ Failed to Process ({failedUploads.length})
              </h3>
              <div className="space-y-3">
                {failedUploads.map((result, index) => (
                  <div key={index} className="flex items-center justify-between p-3 bg-red-50 rounded-lg">
                    <div>
                      <div className="font-medium text-gray-900">{result.filename}</div>
                      <div className="text-sm text-red-600 mt-1">{result.error}</div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default UploadPage; 