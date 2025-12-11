import torch
import re
from transformers import pipeline

class ChatSummarizer:
    def __init__(self):
        # device=-1 for CPU, device=0 for GPU
        device = 0 if torch.cuda.is_available() else -1
        print(f"Loading model on device: {'GPU' if device == 0 else 'CPU'}...")
        self.summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6", device=device)

    def clean_whatsapp_log(self, text):
        """
        Removes timestamps and metadata from WhatsApp exports to help the AI focus.
        """
        # Pattern 1: [12/11/25, 10:00:00 AM] User: Message
        text = re.sub(r'\[.*?\]', '', text)
        
        # Pattern 2: 12/11/25, 10:00 AM - User: Message
        text = re.sub(r'\d{1,2}/\d{1,2}/\d{2,4}, \d{1,2}:\d{2}\s?[APap][Mm]\s-\s', '', text)
        
        # Pattern 3: Remove empty lines and extra spaces
        lines = text.split('\n')
        clean_lines = [line.strip() for line in lines if line.strip() and "<Media omitted>" not in line]
        
        return " ".join(clean_lines)

    def chunk_text(self, text, max_chunk_size=500):
        words = text.split()
        chunks = []
        current_chunk = []
        current_length = 0

        for word in words:
            current_chunk.append(word)
            current_length += 1
            if current_length >= max_chunk_size:
                chunks.append(" ".join(current_chunk))
                current_chunk = []
                current_length = 0
        
        if current_chunk:
            chunks.append(" ".join(current_chunk))
        return chunks

    def summarize(self, text):
        # 1. SPECIAL STEP: Clean the WhatsApp garbage data
        clean_text = self.clean_whatsapp_log(text)
        
        # If text is too short after cleaning, just return it
        if len(clean_text.split()) < 50:
            return "Chat is too short to summarize."

        # 2. Chunking
        chunks = self.chunk_text(clean_text)
        summaries = []

        # 3. Batch Summarization
        print(f"Processing {len(chunks)} chunks...")
        for chunk in chunks:
            input_len = len(chunk.split())
            if input_len < 30: continue 
            
            try:
                # We adjust max_length dynamically based on input to avoid repetition
                # max_length is roughly 30% of the input length
                dynamic_max = int(input_len * 0.4)
                dynamic_min = int(input_len * 0.1)
                
                # Ensure bounds are valid
                if dynamic_max < 10: dynamic_max = 20
                if dynamic_min < 5: dynamic_min = 5
                
                res = self.summarizer(chunk, max_length=dynamic_max, min_length=dynamic_min, do_sample=False)
                summaries.append(res[0]['summary_text'])
            except Exception as e:
                print(f"Error summarizing chunk: {e}")

        # 4. Final Merge
        full_summary = " ".join(summaries)
        return full_summary

# Instantiate once
engine = ChatSummarizer()