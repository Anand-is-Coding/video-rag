import subprocess
from pathlib import Path


class HyperFramesClient:

    def __init__(self):

        self.project = Path(
            r"C:\Users\Anand\Desktop\hyperframes-project\my-video"
        )

    def render(self):

        print("=" * 60)
        print("Rendering HyperFrames Composition...")
        print("=" * 60)

        import os
        env = os.environ.copy()
        env["PRODUCER_LOW_MEMORY_MODE"] = "true"

        subprocess.run(

            ["npm", "run", "render", "--", "--low-memory-mode", "--workers", "1"],

            cwd=self.project,

            check=True,

            shell=True,

            env=env

        )

        print("=" * 60)
        print("Render Finished")
        print("=" * 60)
