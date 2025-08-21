export interface Document {
  id: number;
  filename: string;
  agreement_type?: string;
  governing_law?: string;
  geography?: string;
  industry?: string;
  created_at?: string;
  [key: string]: any;
}
