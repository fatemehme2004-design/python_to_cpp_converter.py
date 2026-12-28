
code = """name = "Ali"
age = 20
price = 15.5
print(name)"""

lines = code.splitlines()
# splitlines => باعث میشود که تمام متغیر های بالا داخل یک لیست مشخص قرار و به کاربر نمایش داده شود
# print(lines)

result = []

result.append("#include <iostream>")
result.append("#include <string>")
result.append("using namespace std;")
result.append("")
result.append("int main() {")

for line in lines:
    line = line.strip()

    if line.startswith("print"):
        Value = line[6:-1]
        result.append(" cout << " + Value + " << endl;")

    elif "=" in line:
        parts = line.split("=")

        name = parts[0].strip()
        Value = parts[1].strip()

        if Value.startswith('"') and Value.endswith('"'):
            cpp_code = "string " + name + " = " + Value + ";"

        elif Value.isdigit():
            cpp_code = "int " + name + " = " + Value + ";"

        elif Value.replace(".","",1).isdigit():
            cpp_code = "double " + name + " = " + Value + ";"

        else:
            cpp_code = "// unknown data type"

        result.append("    " + cpp_code) 

result.append("   return 0;")
result.append("}")

print("\n".join(result))
