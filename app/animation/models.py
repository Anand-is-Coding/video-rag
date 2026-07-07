from dataclasses import dataclass, field
from typing import List


@dataclass
class AnimationObject:
    type: str
    text: str
    animation: str
    position: str = "center"


@dataclass
class AnimationScene:
    scene_id: int
    title: str
    narration: str
    duration: float
    visual_goal: str
    background: str
    objects: List[AnimationObject] = field(default_factory=list)

