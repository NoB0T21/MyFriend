from utils.get_path import resource_path

class GlobalPath:
    def __init__(self):
        self.folder_path = resource_path("Makima")
    
    def get_path(self):
        return self.folder_path