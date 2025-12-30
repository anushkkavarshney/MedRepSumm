import sys
from transformers import T5ForConditionalGeneration, T5Tokenizer
import torch


# -----------------------------
# Load model + tokenizer
# -----------------------------
MODEL_PATH = "medical_summarizer_model"   # folder you saved from Colab

print("Loading model...")

tokenizer = T5Tokenizer.from_pretrained(MODEL_PATH)
model = T5ForConditionalGeneration.from_pretrained(MODEL_PATH)

device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)

print(f"Model loaded on device: {device}")


# -----------------------------
# Read input text
# -----------------------------
if len(sys.argv) < 2:
    print("\n❌ Please provide medical text to summarize.")
    print("Example:")
    print('   python summarize_report.py "This is a long medical report..."')
    sys.exit()

input_text = sys.argv[1]

# Ensure it's in T5 style:
input_text = "summarize: " + input_text


# -----------------------------
# Tokenize input
# -----------------------------
encoding = tokenizer(
    input_text,
    return_tensors="pt",
    truncation=True,
    max_length=512
).to(device)


# -----------------------------
# Generate summary
# -----------------------------
output = model.generate(
    **encoding,
    max_length=256,
    min_length=50,
    num_beams=6,
    no_repeat_ngram_size=3,
    early_stopping=True
)

summary = tokenizer.decode(output[0], skip_special_tokens=True)

print("\n=== SUMMARY ===\n")
print(summary)
print("\n================\n")
