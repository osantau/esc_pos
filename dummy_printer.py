class DummyPrinter:
    def text(self, txt):
        print(f"[TEXT] {txt}")

    def cut(self):
        print("[CUT]")

    def image(self, path):
        print(f"[IMAGE] {path}")

    def close(self):
        print("[CLOSE]")
