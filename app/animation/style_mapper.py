class StyleMapper:

    def __init__(self):

        self.backgrounds = {

            "white": "#FFFFFF",

            "black": "#111111",

            "dark": "#1E1E1E",

            "light blue":
                "#E3F2FD",

            "soft blue gradient":
                "linear-gradient(135deg,#E0F2FE,#FFFFFF)",

            "blue gradient":
                "linear-gradient(135deg,#DBEAFE,#FFFFFF)",

            "dark blue":
                "#1E3A8A",

            "grid":
                "#F8FAFC",

            "classroom":
                "#F5F5DC"
        }

        self.animations = {

            "fade":
                "fadeIn",

            "fade in":
                "fadeIn",

            "slide":
                "slideUp",

            "slide up":
                "slideUp",

            "grow":
                "grow",

            "zoom":
                "zoomIn",

            "pulse":
                "pulse",

            "draw":
                "draw"

        }

        self.font = "Inter, Arial, sans-serif"

    def background(self, description):

        if not description:

            return "#FFFFFF"

        description = str(description).lower()

        for key, value in self.backgrounds.items():

            if key in description:

                return value

        return "#FFFFFF"

    def animation(self, description):

        if not description:

            return "fadeIn"

        description = str(description).lower()

        for key, value in self.animations.items():

            if key in description:

                return value

        return "fadeIn"

    def font_family(self):

        return self.font
