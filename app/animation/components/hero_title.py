from app.animation.design_system import DesignSystem


class HeroTitleComponent:

    def render(
        self,
        title,
        subtitle="",
        scene_id=1
    ):

        return f"""
<div class="hero-card scene-{scene_id}-object-0">

    <div class="hero-icon">
        ⚡
    </div>

    <div class="hero-title">
        {title}
    </div>

    <div class="hero-subtitle">
        {subtitle}
    </div>

</div>
"""

    def styles(self):

        return f"""
.hero-card {{

    width:900px;

    padding:60px;

    border-radius:{DesignSystem.BORDER_RADIUS};

    background:rgba(255,255,255,0.22);

    backdrop-filter:blur(18px);

    box-shadow:{DesignSystem.CARD_SHADOW};

    display:flex;

    flex-direction:column;

    align-items:center;

    justify-content:center;

}}

.hero-icon {{

    font-size:90px;

    margin-bottom:30px;

}}

.hero-title {{

    font-size:{DesignSystem.TITLE_SIZE};

    font-weight:{DesignSystem.FONT_WEIGHT_BOLD};

    color:{DesignSystem.TEXT};

}}

.hero-subtitle {{

    margin-top:20px;

    font-size:{DesignSystem.SUBTITLE_SIZE};

    color:{DesignSystem.SUBTEXT};

}}
"""
