from PySide6.QtCore import Signal, QThread
from gradio_client import Client

class Generator(QThread):
    slides_ready = Signal(list)     # Emit when slides are ready
    progress = Signal(int)          # Optional: emit progress percentage

    def __init__(self, topic, slide_count, worker_id):
        super().__init__()
        self.topic = topic
        self.slide_count = slide_count
        self.worker_id = worker_id

    def run(self):
        from controller.Controller import Controller  # local import to avoid circular import
        client = Client("amd/gpt-oss-120b-chatbot")
        # Example: You can emit progress signals at key points if possible
        self.progress.emit(10)

        result = client.predict(
            message=self.topic,
            system_prompt=(
                "You are a PPT Generator"
                f'Generate {self.slide_count} slides'
                "Each slide must include:\n"
                "- A title\n"
                "- 3 to 5 bullet points\n\n"
                "Format like this:\n\n"
                "Slide 1:\nTitle:\n <title>\nContent:\n1. bullet 1\n2. bullet 2\n...\n\n"
                "<title> = This is where the slide title is"
                "Content = This is where the content of the slide is related to the title"
                "bullet = the numbering of the contents"
            ),
            temperature=0.7,
            api_name="/chat"
        )

        self.progress.emit(90)

        # Assuming you have ExtractSlides defined somewhere
        slides = Controller._instance.ExtractSlides(result)  # or self.ExtractSlides(result) if in Controller
        self.progress.emit(100)

        self.slides_ready.emit(slides)
