
import whisper

model = whisper.load_model("small")  # tiny, base, small, medium, large
result = model.transcribe(r"audio\agentic-ai-qna.m4a")
print(result["text"])
