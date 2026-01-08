import os

def create_data_file_if_missing(filename="data.txt"):
    if not os.path.exists(filename):
        sample_data = [
            "Alice,Keyboard,2,4.5",
            "Bob,Mouse,1,3.2",
            "Alice,Monitor,1,120",
            "Charlie,USB Cable,5,1.5",
            "Bob,Keyboard,3,4.5",
            "Diana,Headphones,1,89.99"
        ]
        with open(filename, "w", encoding="utf-8") as f:
            for line in sample_data:
                f.write(line + "\n")


def split_and_print(input_file="data.txt"):
    small_lines = []
    high_lines = []

    with open(input_file, "r", encoding="utf-8") as infile:
        lines = infile.readlines()

    print("data.txt:")
    for line in lines:
        print(line.strip())

        user, product, amount, price = line.strip().split(",")
        amount = float(amount)
        price = float(price)
        total = amount * price

        if total < 10:
            small_lines.append(line.strip())
        else:
            high_lines.append(line.strip())

    with open("small.txt", "w", encoding="utf-8") as small:
        for line in small_lines:
            small.write(line + "\n")

    with open("high.txt", "w", encoding="utf-8") as high:
        for line in high_lines:
            high.write(line + "\n")

    print("\n📄 small.txt (price < 10):")
    for line in small_lines:
        print(line)

    print("\n📄 high.txt (price ≥ 10):")
    for line in high_lines:
        print(line)


if __name__ == "__main__":
    create_data_file_if_missing("data.txt")
    split_and_print("data.txt")
