from PySide6.QtCore import QObject, Slot
from generator.Generator import Generator
from pptx import Presentation
from pptx.util import Pt

import re
import os

class Controller(QObject):
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        # Because __init__ runs every time, guard it to initialize once only
        if not hasattr(self, '_initialized'):
            super().__init__()
            self.slide_count = 1
            self.str_topic = ""
            self._initialized = True
            self.workers = []

    @Slot()
    def GeneratePPTAsync(self):
        worker_id = len(self.workers) + 1  # dynamic ID
        worker = Generator(self.str_topic, self.slide_count, worker_id)
        worker.slides_ready.connect(lambda slides, wid=worker_id: self.onSlidesReady(slides, wid))
        worker.progress.connect(lambda p, wid=worker_id: self.onProgress(p, wid))
        worker.finished.connect(lambda: self.CloseThread(worker, worker_id))
        self.workers.append(worker)
        worker.start()

    @Slot(int, int)
    def onProgress(self, progress, worker_id):
        print(f"Worker {worker_id} progress: {progress}%")

    @Slot(list, int)
    def onSlidesReady(self, slides, worker_id):
        import sys
        if getattr(sys, 'frozen', False):
            # Running as PyInstaller bundle
            base_dir = os.path.dirname(sys.executable)
        else:
            # Running as normal script
            base_dir = os.getcwd()
        folder = os.path.join(base_dir, "Powerpoints")
        if not os.path.exists(folder):
            os.makedirs(folder)
        print(f"Worker {worker_id} finished with slides:")
        for i, slide in enumerate(slides, 1):
            print(f"Slide {i} Title: {slide['title']}")
            print("Content:")
            for bullet in slide['content']:
                print(f" - {bullet}")
            print()

        safe_title = re.sub(r'[\\/*?:"<>|]', "", slides[0]['title'])
        filename = os.path.join(folder, f"PPT Generated - {safe_title}.pptx")
        CreatePPTX(slides, filename)

    @Slot(int)
    def SetSlideCount(self, count):
        self.slide_count = count
        print(count)
    
    @Slot(str)
    def SetTopic(self, topic):
        self.str_topic = topic
        print(topic)

    def ParseResult(self, result):
        slides = []
        slide_blocks = re.split(r"Slide \d+:\s*", result)[1:]  # skip empty first split
        
        for block in slide_blocks:
            # Extract title
            title_match = re.search(r"Title:\s*(.+)", block)
            title = title_match.group(1).strip() if title_match else ""
            
            # Extract content bullets (lines starting with number dot)
            content = re.findall(r"^\d+\.\s*(.+)", block, re.MULTILINE)
            
            slides.append({
                "title": title,
                "content": content
            })
        return slides
    def ExtractSlides(self, full_text):
        # Find last occurrence of Slide 1:
        start_index = full_text.rfind("Slide 1:")
        if start_index == -1:
            return []
        slides_text = full_text[start_index:]
        return self.ParseResult(slides_text)
    
    def CloseThread(self, worker, worker_id):
        print(f"Worker {worker_id} finished")
        if worker in self.workers:
            self.workers.remove(worker)

def CreatePPTX(slides, filename="output.pptx"):
    prs = Presentation()
    for slide_data in slides:
        slide_layout = prs.slide_layouts[1]  # Title and Content layout
        slide = prs.slides.add_slide(slide_layout)

        # Set title
        title_placeholder = slide.shapes.title
        title_placeholder.text = slide_data['title']

        # Set content (bullets)
        content_placeholder = slide.placeholders[1]
        text_frame = content_placeholder.text_frame
        text_frame.clear()  # Clear default text

        for bullet in slide_data['content']:
            p = text_frame.add_paragraph()
            p.text = bullet
            p.level = 0  # bullet level, 0 for top-level bullet
            p.font.size = Pt(18)

    prs.save(filename)
    print(f"PPT saved as {filename}")
