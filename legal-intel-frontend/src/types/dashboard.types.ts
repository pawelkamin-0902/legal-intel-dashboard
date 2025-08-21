import { Document } from "./document.types";

type RecordType = Record<string, number>;

export interface DashboardData {
  total_documents: number;
  agreement_types: RecordType;
  jurisdictions: RecordType;
  industries: RecordType;
  geographies: RecordType;
  recent_documents: Document[];
}
