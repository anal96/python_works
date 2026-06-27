class AItools:
    name:str
    vendor:str
    model:str
    
    def chat(self):
        print("Chatting")
        
    def image_generation(self):
        print("Image generation")


chatgpt=AItools()
chatgpt.chat()

cursor=AItools()
cursor.image_generation()