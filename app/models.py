import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import numpy as np

class Phi2Model:
    def __init__(self):
        self.model_name = "microsoft/phi-2"
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name, trust_remote_code=True)
        
        
        dtype = torch.float32
        self.model = AutoModelForCausalLM.from_pretrained(
            self.model_name,
            trust_remote_code=True,
            torch_dtype=dtype,
            low_cpu_mem_usage=True,  # Tiết kiệm RAM khi load
            device_map="cpu"  # Explicit CPU cho container nhẹ
        )
        self.model.eval()

    def get_embedding(self, text: str) -> np.ndarray:
        """Biến text thành vector embedding (average pooling từ last hidden states)."""
        inputs = self.tokenizer(text, return_tensors="pt", truncation=True, max_length=512).to(self.model.device)
        with torch.no_grad():
            outputs = self.model(**inputs, output_hidden_states=True)
            # Lấy last hidden state, average pooling qua dimensions (batch, seq_len) -> vector 2560 dims (Phi-2 hidden size)
            last_hidden = outputs.hidden_states[-1]
            embedding = last_hidden.mean(dim=1).cpu().numpy().flatten()
        return embedding

    def generate_response(self, query: str, context: str) -> str:
        """Generate response dựa trên query + context."""
        # Prompt template đơn giản cho RAG (Retrieval-Augmented Generation)
        prompt = f"Context: {context}\n\nQuestion: {query}\n\nAnswer:"
        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024).to(self.model.device)
        with torch.no_grad():
            output_ids = self.model.generate(
                **inputs,
                max_new_tokens=200,  # Giới hạn độ dài response
                do_sample=True,
                temperature=0.7,  # Độ sáng tạo
                top_p=0.9,
                eos_token_id=self.tokenizer.eos_token_id
            )
        response = self.tokenizer.decode(output_ids[0], skip_special_tokens=True)
        # Cắt phần prompt ra khỏi response
        response = response.split("Answer:")[-1].strip()
        return response

# Instance global để load model một lần (tiết kiệm tài nguyên)
phi2 = Phi2Model()