from functions.get_file_content import get_file_content

# print("Result for lorem.txt:")
# print(get_file_content("calculator", "lorem.txt"))

print("Result for main.py:")
print(get_file_content("calculator", "main.py"))
print("result for calculator.py:")
print(get_file_content("calculator", "pkg/calculator.py"))
print("result for /bin/cat")
print(get_file_content("calculator", "/bin/cat"))
print("result for does_not_exist.py")
print(get_file_content("calculator", "pkg/does_not_exist.py"))