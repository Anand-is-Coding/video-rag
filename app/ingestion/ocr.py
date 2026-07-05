import os

# Prevent Windows DLL conflicts between PyTorch and PaddlePaddle OpenMP runtimes
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
# Disable PaddleX oneDNN/PIR engine on Windows to prevent NotImplementedError in onednn_instruction.cc
os.environ["PADDLE_PDX_ENABLE_MKLDNN_BYDEFAULT"] = "False"
os.environ["FLAGS_enable_pir_api"] = "0"
os.environ["FLAGS_enable_pir_in_executor"] = "0"
os.environ["FLAGS_use_mkldnn"] = "0"

from paddleocr import PaddleOCR


class OCRExtractor:

    def __init__(self):

        self.ocr = PaddleOCR(

            use_angle_cls=True,

            lang="en"

        )

    def extract(self, frames):

        results = []

        for frame in frames:

            prediction = self.ocr.ocr(frame["path"])

            extracted_text = []

            if prediction and prediction[0]:

                for line in prediction[0]:

                    extracted_text.append(line[1][0])

            results.append({

                "frame": frame["frame"],

                "timestamp": frame["timestamp"],

                "text": " ".join(extracted_text)

            })

        return results
