import sys
import os

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

from app.pipeline.video_pipeline import VideoPipeline


def main():

    pipeline = VideoPipeline()

    pipeline.run()

    # Prevent OpenMP/MKL thread pool deadlock on Windows during Python interpreter shutdown
    os._exit(0)


if __name__ == "__main__":
    main()
