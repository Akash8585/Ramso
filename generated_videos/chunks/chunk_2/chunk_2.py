
from manim import *

class VideoScene(Scene):
    def construct(self):
        # Text animation using actual content for 3 seconds
        text = Text("Have you ever wondered how your smartphone predicts what word you\'ll type next? ...", font_size=32, color=WHITE)
        text.scale_to_fit_width(11)
        self.play(Write(text), run_time=1.5)
        self.wait(1.5)

        # Ensure total duration is 3 seconds
        self.wait(0.5)  # Final pause