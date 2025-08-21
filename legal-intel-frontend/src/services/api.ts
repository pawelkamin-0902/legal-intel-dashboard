import axios from "axios";
import {
  Document,
  QueryResponse,
  DashboardData,
  UploadResponse,
  QuerySuggestion,
} from "../types";

const API_BASE_URL = "http://localhost:8000";

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

export const apiService = {
  // Upload documents
  uploadDocuments: async (files: File[]): Promise<UploadResponse> => {
    const formData = new FormData();
    files.forEach((file) => {
      formData.append("files", file);
    });

    const response = await api.post("/upload", formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });
    return response.data;
  },

  // Process queries
  processQuery: async (query: string): Promise<QueryResponse> => {
    const response = await api.post("/query", { query });
    return response.data;
  },

  // Get query suggestions
  getQuerySuggestions: async (): Promise<QuerySuggestion> => {
    const response = await api.get("/query/suggestions");
    return response.data;
  },

  // Get dashboard data
  getDashboardData: async (): Promise<DashboardData> => {
    const response = await api.get("/dashboard");
    return response.data;
  },

  // Get all documents
  getAllDocuments: async (): Promise<Document[]> => {
    const response = await api.get("/dashboard/documents");
    return response.data;
  },

  // Health check
  healthCheck: async (): Promise<{ status: string }> => {
    const response = await api.get("/health");
    return response.data;
  },
};

export default apiService;
