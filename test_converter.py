import sys
sys.stdout.reconfigure(encoding='utf-8')

from app.rag.transcript_to_merged import TranscriptToMergedConverter

converter = TranscriptToMergedConverter()

merged = converter.convert(
    "transcripts/shraddha.json"
)

print(f"[OK] Merged JSON created at: {merged}")
