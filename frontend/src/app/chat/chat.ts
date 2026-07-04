import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';

import { ChatService } from '../services/chat.service';
import { ChatMessage } from '../models/chat.model';

@Component({
  selector: 'app-chat',
  imports: [FormsModule],
  templateUrl: './chat.html',
  styleUrl: './chat.css',
})
export class Chat {
  private readonly chatService = inject(ChatService);

  protected readonly messages = signal<ChatMessage[]>([]);
  protected readonly query = signal('');
  protected readonly loading = signal(false);
  protected readonly error = signal<string | null>(null);

  send(): void {
    const question = this.query().trim();
    if (!question || this.loading()) {
      return;
    }

    this.messages.update((msgs) => [...msgs, { role: 'user', text: question }]);
    this.query.set('');
    this.loading.set(true);
    this.error.set(null);

    this.chatService.ask(question).subscribe({
      next: (response) => {
        this.messages.update((msgs) => [
          ...msgs,
          { role: 'assistant', text: response.answer, sources: response.sources },
        ]);
        this.loading.set(false);
      },
      error: () => {
        this.error.set('Could not reach the assistant. Is the backend running on port 8000?');
        this.loading.set(false);
      },
    });
  }
}
