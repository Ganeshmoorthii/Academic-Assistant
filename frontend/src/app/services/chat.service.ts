import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { ChatRequest, ChatResponse } from '../models/chat.model';

@Injectable({ providedIn: 'root' })
export class ChatService {
  private readonly http = inject(HttpClient);

  // FastAPI runs on 8000 by default (see backend/app/main.py CORS config,
  // which allows requests from the Angular dev server on 4200).
  private readonly apiUrl = 'http://localhost:8000/chat/';

  ask(query: string, nResults = 5): Observable<ChatResponse> {
    const body: ChatRequest = { query, n_results: nResults };
    return this.http.post<ChatResponse>(this.apiUrl, body);
  }
}
