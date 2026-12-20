class TextEditor:
    def __init__(self):
        self.document = ""
        self.undo_stack = []
        self.redo_stack = []

    def write(self, text):
        self.document = self.document + text
        self.undo_stack.append(("write", text))
        self.redo_stack = []

    def delete(self, n_chars):
        removed = self.document[-n_chars:]
        self.document = self.document[:-n_chars]
        self.undo_stack.append(("delete", removed))
        self.redo_stack = []

    def undo(self):
        if len(self.undo_stack) == 0:
            print("Nothing to undo")
            return
        action, text = self.undo_stack.pop()
        if action == "write":
            self.document = self.document[:-len(text)]
        else:
            self.document = self.document + text
        self.redo_stack.append((action, text))

    def redo(self):
        if len(self.redo_stack) == 0:
            print("Nothing to redo")
            return
        action, text = self.redo_stack.pop()
        if action == "write":
            self.document = self.document + text
        else:
            self.document = self.document[:-len(text)]
        self.undo_stack.append((action, text))


editor = TextEditor()
editor.write("Hello")
print("write('Hello')   ->", editor.document)
editor.write(" World")
print("write(' World')  ->", editor.document)
editor.delete(3)
print("delete(3)        ->", editor.document)
editor.undo()
print("undo()           ->", editor.document)
editor.undo()
print("undo()           ->", editor.document)
editor.redo()
print("redo()           ->", editor.document)
editor.redo()
print("redo()           ->", editor.document)
editor.redo()