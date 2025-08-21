import { Document } from "./document.types";
export interface QueryResponse {
  results: Document[];
  columns: string[];
  total_count: number;
  query: string;
  filters_applied: Record<string, string>;
}

export interface QuerySuggestion {
  suggestions: string[];
}
