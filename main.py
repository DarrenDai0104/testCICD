class PythonClass:
    def __init__(self):
        super().__init__()
        self.v1 = 2
        self.v2 = 16

    def add_function(self):
        add_num = self.v1 + self.v2
        return add_num + add_num + add_num


def main():
    pythonClass = PythonClass()
    answer = pythonClass.add_function()
    print(f"answer: {answer}")
    print(f"answer: {answer}")
    print(f"answer: {answer}")


if __name__ == "__main__":
    main()
