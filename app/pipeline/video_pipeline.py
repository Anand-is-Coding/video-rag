from pathlib import Path

from app.services.s3_service import S3Service

from app.ingestion.extract_audio import AudioExtractor
from app.ingestion.transcribe import VideoTranscriber
from app.ingestion.extract_frames import FrameExtractor
from app.ingestion.scene_detector import SceneDetector
from app.ingestion.ocr import OCRExtractor
from app.ingestion.merge_content import ContentMerger

from app.rag.index_builder import IndexBuilder

from app.generation.script_generator import ScriptGenerator

from app.utils.logger import PipelineLogger


class VideoPipeline:

    def __init__(self):

        self.s3_service = S3Service()

        self.audio_extractor = AudioExtractor()

        self.transcriber = VideoTranscriber()

        self.frame_extractor = FrameExtractor()

        self.scene_detector = SceneDetector()

        self.ocr_extractor = OCRExtractor()

        self.content_merger = ContentMerger()

        self.index_builder = IndexBuilder()

        self.script_generator = ScriptGenerator()

    def run(self):

        PipelineLogger.title("VIDEO PIPELINE STARTED")

        try:
            local_video = self._download_video()
            audio_file = self._extract_audio(local_video)
            transcript_file = self._transcribe_audio(audio_file)
            frames = self._extract_frames(local_video)
            ocr_results = self._run_ocr(frames)
            merged_file = self._merge_content(
                transcript_file,
                ocr_results
            )
            index = self._build_index(
                merged_file
            )
            script = self._generate_script()
            PipelineLogger.title("FINAL SCRIPT")
            print(script, flush=True)
            script_path = self._save_script(
                script,
                local_video
            )
            self._upload_script(script_path)
        except Exception:
            return

    def _download_video(self):

        try:

            PipelineLogger.title("STEP 0 : DOWNLOADING LATEST VIDEO")

            latest_video = self.s3_service.get_latest_video()

            local_video = self.s3_service.download_video(latest_video)

            PipelineLogger.success(
                f"Downloaded video successfully: {local_video}"
            )

            return local_video

        except Exception as e:

            PipelineLogger.error(
                f"Download Stage Failed: {e}"
            )

            raise

    def _extract_audio(self, local_video):

        try:

            PipelineLogger.title("STEP 1 : EXTRACTING AUDIO")

            audio_file = self.audio_extractor.extract(local_video)

            PipelineLogger.success(
                f"Audio extracted successfully: {audio_file}"
            )

            return audio_file

        except Exception as e:

            PipelineLogger.error(
                f"Audio Extraction Failed: {e}"
            )

            raise

    def _transcribe_audio(self, audio_file):

        try:

            PipelineLogger.title("STEP 2 : TRANSCRIBING AUDIO")

            transcript_file = self.transcriber.transcribe(audio_file)

            PipelineLogger.success(
                f"Transcript generated successfully: {transcript_file}"
            )

            return transcript_file

        except Exception as e:

            PipelineLogger.error(
                f"Transcription Failed: {e}"
            )

            raise

    def _extract_frames(self, local_video):

        try:

            PipelineLogger.title("STEP 3 : EXTRACTING FRAMES")

            # Old
            # frames = self.frame_extractor.extract(local_video)

            # New optimized scene detector
            frames = self.scene_detector.detect(local_video)

            PipelineLogger.success(
                f"Extracted {len(frames)} frames."
            )

            return frames

        except Exception as e:

            PipelineLogger.error(
                f"Frame Extraction Failed: {e}"
            )

            raise

    def _run_ocr(self, frames):

        try:

            PipelineLogger.title("STEP 4 : RUNNING OCR")

            ocr_results = self.ocr_extractor.extract(frames)

            PipelineLogger.success(
                f"OCR completed successfully on {len(ocr_results)} frames."
            )

            return ocr_results

        except Exception as e:

            PipelineLogger.error(
                f"OCR Failed: {e}"
            )

            raise

    def _merge_content(self, transcript_file, ocr_results):

        try:

            PipelineLogger.title("STEP 5 : MERGING CONTENT")

            merged_file = self.content_merger.merge(
                transcript_file,
                ocr_results
            )

            PipelineLogger.success(
                f"Merged file created successfully: {merged_file}"
            )

            return merged_file

        except Exception as e:

            PipelineLogger.error(
                f"Content Merge Failed: {e}"
            )

            raise

    def _build_index(self, merged_file):

        try:

            PipelineLogger.title("STEP 6 : BUILDING VECTOR INDEX")

            index = self.index_builder.build_from_file(
                merged_file
            )

            PipelineLogger.success(
                "Vector index built successfully."
            )

            return index

        except Exception as e:

            PipelineLogger.error(
                f"Vector Index Failed: {e}"
            )

            raise

    def _generate_script(self):

        try:

            PipelineLogger.title("STEP 7 : GENERATING SCRIPT")

            script = self.script_generator.generate()

            PipelineLogger.success(
                "Script generated successfully."
            )

            return script

        except Exception as e:

            PipelineLogger.error(
                f"Script Generation Failed: {e}"
            )

            raise

    def _save_script(self, script, local_video):

        try:

            PipelineLogger.title("STEP 8 : SAVING SCRIPT")

            output_dir = Path("outputs")
            output_dir.mkdir(
                exist_ok=True
            )

            script_name = (
                Path(local_video).stem
                + "_script.txt"
            )

            script_path = output_dir / script_name

            with open(
                script_path,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(script)

            PipelineLogger.success(
                f"Script saved successfully: {script_path}"
            )

            return script_path

        except Exception as e:

            PipelineLogger.error(
                f"Saving Script Failed: {e}"
            )

            raise

    def _upload_script(self, script_path):

        try:

            PipelineLogger.title("STEP 9 : UPLOADING SCRIPT")

            s3_path = self.s3_service.upload_script(
                script_path
            )

            PipelineLogger.success(
                f"Uploaded to S3: {s3_path}"
            )

        except Exception as e:

            PipelineLogger.error(
                f"Upload Failed: {e}"
            )

            raise
