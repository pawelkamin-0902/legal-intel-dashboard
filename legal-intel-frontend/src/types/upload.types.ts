export interface UploadResult {
  filename: string;
  status: "success" | "error";
  id?: number;
  metadata?: {
    agreement_type?: string;
    governing_law?: string;
    geography?: string;
    industry?: string;
  };
  error?: string;
}

export interface UploadResponse {
  message: string;
  results: UploadResult[];
  successful: number;
  failed: number;
}
