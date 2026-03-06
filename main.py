#
#  Import LIBRARIES
#  Import FILES
#  ______________________
#


def read_csv(filename: str) -> list[None] | list[str | int]:
    data: list[str | int] = []
    try:
        with open(file=filename, mode="r") as file:
            lines: list[str] = file.readlines()
        for line in lines[1:]:
            print(line)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        return []
    except ValueError as e:
        print(f"Error: could not parse data - {e}")
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []
    return data


def main():
    print("Hello from flchart-o-o!")
    data: list[int | str] | list[None] = read_csv(filename="data.csv")

    print(data)


if __name__ == "__main__":
    main()
