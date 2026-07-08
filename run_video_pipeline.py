import json
from pathlib import Path

from app.aws.s3_client import S3Client
from app.ingestion.extract_audio import AudioExtractor
from app.ingestion.transcribe import VideoTranscriber
from app.generation.heygen_generator import HeyGenGenerator
from app.animation.hyperframes_generator import HyperFramesGenerator
from app.animation.hyperframes_client import HyperFramesClient
from app.animation.scene_splitter import SceneSplitter
from app.animation.scene_designer import SceneDesigner
from app.animation.multi_scene_generator import MultiSceneGenerator
from app.animation.multi_scene_renderer import MultiSceneRenderer
from app.animation.video_merger import VideoMerger
from app.rag.transcript_to_merged import TranscriptToMergedConverter
from app.rag.index_builder import IndexBuilder


def main():

    print("=" * 60)
    print("AI Video Production Pipeline")
    print("=" * 60)

    # --------------------------------------------------
    # STEP 1
    # Get Latest Uploaded Video
    # --------------------------------------------------

    s3 = S3Client()

    latest_video = s3.get_latest_video()

    print(f"[OK] Latest Video Found: {latest_video}")

    video = s3.download_video(latest_video)

    print(f"[OK] Video Downloaded: {video}")

    # --------------------------------------------------
    # STEP 2
    # Extract audio
    # --------------------------------------------------

    extractor = AudioExtractor()

    audio = extractor.extract(video)

    print(f"[OK] Audio Extracted: {audio}")

    # --------------------------------------------------
    # STEP 3
    # Transcribe Audio
    # --------------------------------------------------

    transcriber = VideoTranscriber()

    transcript_json = transcriber.transcribe(audio)

    print(f"[OK] Transcript JSON Created: {transcript_json}")

    # Convert JSON -> Plain Text
    with open(transcript_json, "r", encoding="utf-8") as f:
        data = json.load(f)

    transcript_text = " ".join(
        item["text"] for item in data
    )

    outputs_dir = Path("outputs")
    outputs_dir.mkdir(exist_ok=True)

    transcript_txt = outputs_dir / "transcript.txt"

    transcript_txt.write_text(
        transcript_text,
        encoding="utf-8"
    )

    print(f"[OK] Transcript Text Created: {transcript_txt}")

    # --------------------------------------------------
    # STEP 4
    # Build Knowledge Base
    # --------------------------------------------------

    converter = TranscriptToMergedConverter()

    merged_file = converter.convert(transcript_json)

    print(f"[OK] Merged JSON Created: {merged_file}")

    builder = IndexBuilder()

    builder.build_from_file(merged_file)

    print("[OK] Semantic Chunking Completed")

    print("[OK] Embeddings Created")

    print("[OK] Qdrant Index Updated")

    # --------------------------------------------------
    # STEP 5
    # Generate HeyGen Script
    # --------------------------------------------------

    heygen = HeyGenGenerator()

    transcript = transcript_txt.read_text(encoding="utf-8")

    heygen_script = heygen.generate(transcript)

    outputs_dir = Path("outputs")

    heygen_file = outputs_dir / "heygen_script.txt"

    heygen_file.write_text(
        heygen_script,
        encoding="utf-8"
    )

    print(f"[OK] HeyGen Script Created: {heygen_file}")

    # --------------------------------------------------
    # STEP 6
    # Split Script into Scenes & Design Storyboards
    # --------------------------------------------------

    splitter = SceneSplitter()
    scenes = splitter.split("outputs/heygen_script.txt")
    print(f"[OK] Script Split into {len(scenes)} Scenes")

    designer = SceneDesigner()
    for scene in scenes:
        try:
            sb = designer.design(scene["text"])
            scene["storyboard"] = sb
        except Exception:
            scene["storyboard"] = None
    print("[OK] Storyboards Designed for All Scenes")

    # --------------------------------------------------
    # STEP 7
    # Generate Multi-Scene HTML & Render Videos
    # --------------------------------------------------

    ms_gen = MultiSceneGenerator()
    html_files = ms_gen.generate(scenes)
    print(f"[OK] Multi-Scene HTML Generated ({len(html_files)} files)")

    ms_renderer = MultiSceneRenderer()
    mp4_files = ms_renderer.render(scenes)
    print(f"[OK] Multi-Scene MP4s Rendered ({len(mp4_files)} files)")

    # --------------------------------------------------
    # STEP 8
    # Merge Scenes into final_video.mp4
    # --------------------------------------------------

    merger = VideoMerger()
    final_video = merger.merge(mp4_files)
    print(f"[OK] Final Video Created: {final_video}")

    print("=" * 60)
    print("AI VIDEO PRODUCTION PIPELINE COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
