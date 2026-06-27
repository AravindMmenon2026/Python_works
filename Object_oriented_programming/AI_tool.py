class Altool:
    name:str
    vendor:str
    model:str
    def chat(self):
        print("Ai tool can chat")
    def image_generation(self):
        print("Ai can generate image")
chatgpt=Altool()
chatgpt.chat()
chatgpt.image_generation()
claude=Altool()
claude.chat()