import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load GEMINI_API_KEY from your local .env file
load_dotenv(Path(__file__).resolve().parent / "configs" / ".env")

#load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")


if not api_key:
    raise SystemExit("Missing GEMINI_API_KEY. Add it to your .env file first.")

client = genai.Client(api_key=api_key)

# Optional: quick specialization tags for current flagship/specialized model families
SPECIALIZATIONS = {
    "gemini-4-carbon": "Flagship reasoning, complex software engineering, multimodal & science",
    "gemini-4-neon": "Balanced flagship reasoning & agentic workflows",
    "gemini-helium": "High-volume intelligence, speed & parallel sub-agents",
    "gemini-4-hydrogen": "Fast, cost-efficient reasoning & tool calling",
    "gemini-3.8-flash": "General-purpose fast text/multimodal & agent loops",
    "gemini-3.6-flash": "Lightweight fast text/multimodal",
    "gemini-3.5-flash-lite": "Ultra-fast, lowest-cost high-throughput tasks",
    "gemini-live-1": "Real-time conversational audio/video (WebRTC / WebSocket)",
    "gemini-live-duplex-1": "Full-duplex audio-visual peer (v1beta Live API)",
    "gemini-transcribe-1": "Speech-to-text for pre-recorded audio",
    "gemini-3.8-flash-tts": "Expressive studio-grade text-to-speech",
    "gemini-3.8-flash-lite-tts": "High-throughput text-to-speech",
    "gemini-nano-banana-3": "Image generation & editing (transparency/layers)",
    "gemini-3.1-flash-image": "Fast production image generation",
    "gemini-omni-1.2-flash": "Fast video generation & editing with native audio",
}

def get_specialization(model_id: str, fallback_desc: str | None) -> str:
    clean_id = model_id.removeprefix("models/")
    if clean_id in SPECIALIZATIONS:
        return SPECIALIZATIONS[clean_id]
    return (fallback_desc or "General / specialized Gemini API model").strip()

print(f"{'MODEL ID':<38} | {'IN / OUT TOKENS':<18} | {'ACTIONS & SPECIALIZATION'}")
print("-" * 115)

for model in client.models.list():
    name = model.name.removeprefix("models/")
    in_tok = getattr(model, "input_token_limit", "?")
    out_tok = getattr(model, "output_token_limit", "?")
    actions = ", ".join(getattr(model, "supported_actions", []) or [])
    desc = get_specialization(name, getattr(model, "description", None))

    print(f"{name:<38} | {str(in_tok):>7} / {str(out_tok):<8} | [{actions}] {desc}")