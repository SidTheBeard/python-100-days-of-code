try:
    file = open("a_file.txt")
    a_dict = {"key": "val"}
    print(a_dict["key"])
except FileNotFoundError:
    file = open("a_file.txt", "w")
    file.write("Something")
except KeyError as err:
    print(f"The key {err} does not exist")
else:
    content = file.read()
    print(content)
finally:
    raise KeyError()