export interface ChatSource {
  semester: number | null;
  subject_code: string | null;
  type: string | null;
  estimated: boolean | null;
}

export interface ChatRequest {
  query: string;
  n_results?: number;
}

export interface ChatResponse {
  answer: string;
  sources: ChatSource[];
}

export interface ChatMessage {
  role: 'user' | 'assistant';
  text: string;
  sources?: ChatSource[];
}
