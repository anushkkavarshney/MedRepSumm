import os
import asyncio
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch
from concurrent.futures import ThreadPoolExecutor


MODEL_DIR = "facebook/bart-large-cnn"



# global placeholders
_tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
_model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_DIR)

_executor = ThreadPoolExecutor(max_workers=1)




def load_model():
    global _tokenizer, _model
    if _tokenizer is None or _model is None:
        _tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
        _model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_DIR)
        # use cpu by default; if GPU available, move model to cuda
        device = "cuda" if torch.cuda.is_available() else "cpu"
        _model.to(device)




async def generate_summary(text: str, max_len: int = 200):
    # ensure model loaded
    loop = asyncio.get_event_loop()
    await loop.run_in_executor(_executor, load_model)


    def _gen():
        inputs = _tokenizer("summarize: " + text, return_tensors="pt", truncation=True, max_length=512)
        device = "cuda" if torch.cuda.is_available() else "cpu"
        inputs = {k: v.to(device) for k, v in inputs.items()}
        out = _model.generate(
            **inputs,
            max_length=max_len,
            num_beams=4,
            no_repeat_ngram_size=3,
            early_stopping=True
        )
        return _tokenizer.decode(out[0], skip_special_tokens=True)


    summary = await loop.run_in_executor(_executor, _gen)
    return summary              