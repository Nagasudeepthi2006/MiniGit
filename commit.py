import hashlib
import time

class Commit:
    def __init__(self, message, files, parent=None):
        self.message = message
        self.files = files.copy()
        self.parent = parent
        self.timestamp = time.time()
        self.commit_id = self._generate_id()
    
    def _generate_id(self):
        content = f"{self.message}{self.timestamp}{self.parent}"
        return hashlib.sha1(content.encode()).hexdigest()[:7]
    
    def __repr__(self):
        return f"Commit({self.commit_id}, '{self.message}')"
