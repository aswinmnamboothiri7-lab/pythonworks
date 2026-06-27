class Aitools:
    name: str
    vendor: str
    model: str
    def chat(self):
        print("ai chat")
    def image_generation(self):
        print("AI image generating")
gemini=Aitools()
gemini.chat()
gemini.image_generation()
claude=Aitools
claude.chat()
claude.image_generation()