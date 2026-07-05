import re
from datetime import timedelta


class ContextFormatter:

    def is_useful_text(self, text: str) -> bool:
        if not text:
            return False

        text = text.strip()

        # Too short
        if len(text) < 5:
            return False

        # Mostly isolated characters
        words = text.split()
        if len(words) > 5 and all(len(word) == 1 for word in words):
            return False

        # No alphabetic characters
        if not re.search(r"[A-Za-z]", text):
            return False

        return True

    def seconds_to_time(self, seconds):

        return str(
            timedelta(seconds=int(seconds))
        )

    def format(self, nodes):

        # Keep the original lecture order
        nodes = sorted(
            nodes,
            key=lambda node: node.metadata.get("start", 0)
        )

        context = []

        video_name = "Unknown Video"

        if nodes:

            video_name = nodes[0].metadata.get(
                "source_name",
                "Unknown Video"
            )

        context.append("=" * 70)
        context.append("VIDEO KNOWLEDGE")
        context.append("=" * 70)

        context.append(f"Video : {video_name}")

        context.append("")

        for index, node in enumerate(nodes, start=1):

            metadata = node.metadata

            start = metadata.get("start", 0)
            end = metadata.get("end", 0)

            context.append("=" * 70)

            context.append(
                f"SCENE {index}"
            )

            context.append("=" * 70)

            context.append(
                f"Timeline : {self.seconds_to_time(start)}"
                f" → "
                f"{self.seconds_to_time(end)}"
            )

            context.append("")

            context.append(
                "Narration Source"
            )

            context.append("--------------------")

            speaker = metadata.get(
                "speaker",
                ""
            )

            if speaker:

                context.append(speaker)

            else:

                context.append(node.text)

            context.append("")

            slide = metadata.get(
                "slide_text",
                ""
            )

            if self.is_useful_text(slide):

                context.append(
                    "Visual Source"
                )

                context.append("--------------------")

                context.append(slide)

                context.append("")

        return "\n".join(context)
