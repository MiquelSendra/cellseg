class Tissue:
    def __init__(self, *args):
        print("Hello from Tissue")
        self.arg = args[0]


def run_app():
    my_obj = Tissue("Hi!")
    print(f"{my_obj.arg = }")
