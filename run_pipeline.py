from pathlib import Path

from app.generation.heygen_generator import HeyGenGenerator
from app.animation.hyperframes_generator import HyperFramesGenerator
from app.animation.hyperframes_client import HyperFramesClient


def main():

    print("=" * 60)
    print("AI Video Pipeline")
    print("=" * 60)

    # --------------------------------------------------
    # STEP 1
    # Read transcript
    # --------------------------------------------------

    transcript = Path(
        "outputs/transcript.txt"
    ).read_text(encoding="utf-8")

    print("✓ Transcript Loaded")

    # --------------------------------------------------
    # STEP 2
    # Generate HeyGen Script
    # --------------------------------------------------

    heygen = HeyGenGenerator()

    heygen_script = heygen.generate(transcript)

    Path(
        "outputs/heygen_script.txt"
    ).write_text(
        heygen_script,
        encoding="utf-8"
    )

    print("✓ HeyGen Script Generated")

    # --------------------------------------------------
    # STEP 3
    # Generate HyperFrames HTML
    # --------------------------------------------------

    hf = HyperFramesGenerator()

    hf.generate(heygen_script)

    print("✓ HyperFrames HTML Generated")

    # --------------------------------------------------
    # STEP 4
    # Render MP4
    # --------------------------------------------------

    renderer = HyperFramesClient()

    renderer.render()

    print("✓ Animation Rendered")

    print("=" * 60)
    print("PIPELINE COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
