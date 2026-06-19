import os
import json
import datetime

class EchoCore:
    """
    A conceptual framework for on-device autonomous AI.
    Focuses on local data synthesis and offline learning.
    """
    def __init__(self, storage_path="./local_brain"):
        self.storage_path = storage_path
        if not os.path.exists(storage_path):
            os.makedirs(storage_path)
        self.knowledge_base = self.load_knowledge()

    def load_knowledge(self):
        kb_file = os.path.join(self.storage_path, "kb.json")
        if os.path.exists(kb_file):
            with open(kb_file, 'r') as f:
                return json.load(f)
        return {"memories": [], "associations": {}}

    def ingest_data(self, content, tags=None):
        """Simulates ingesting new data locally."""
        entry = {
            "timestamp": str(datetime.datetime.now()),
            "content": content,
            "tags": tags or []
        }
        self.knowledge_base["memories"].append(entry)
        self.synthesize_associations(entry)
        self.save_knowledge()
        return f"Memory stored locally. Total memories: {len(self.knowledge_base['memories'])}"

    def synthesize_associations(self, new_entry):
        """
        The 'Revolutionary' part: autonomously finding links 
        between new and old data without user input.
        """
        content = new_entry["content"].lower()
        for old_entry in self.knowledge_base["memories"][:-1]:
            # Simple keyword-based association (simulating a vector search)
            common_words = set(content.split()) & set(old_entry["content"].lower().split())
            if len(common_words) > 2:
                link = f"Association found via: {list(common_words)[:3]}"
                self.knowledge_base["associations"][new_entry["timestamp"]] = {
                    "linked_to": old_entry["timestamp"],
                    "reason": link
                }

    def save_knowledge(self):
        kb_file = os.path.join(self.storage_path, "kb.json")
        with open(kb_file, 'w') as f:
            json.dump(self.knowledge_base, f, indent=4)

if __name__ == "__main__":
    ai = EchoCore()
    print(ai.ingest_data("The user likes dark coffee in the morning.", ["preference", "habit"]))
    print(ai.ingest_data("Coffee shops near the park are usually quiet.", ["location", "coffee"]))
    print("AI is synthesizing information...")
    print(f"Associations: {json.dumps(ai.knowledge_base['associations'], indent=2)}")
