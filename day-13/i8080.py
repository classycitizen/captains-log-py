```python
import random
import pyttsx3

ram = [0] * 256
reg = {"A": 0, "B": 0}

start = int(input("Starting value for A: "))

program = [
    0x3E, start,
    0x06, random.randint(1, 10),
    0x80,
    0x3C,
    0xD3, 1,
    0x76
]

for i in range(len(program)):
    ram[i] = program[i]

def run():
    pc = 0
    while True:
        op = ram[pc]

        if op == 0x3E:
            reg["A"] = ram[pc + 1]
            pc += 2
        elif op == 0x06:
            reg["B"] = ram[pc + 1]
            pc += 2
        elif op == 0x80:
            reg["A"] = (reg["A"] + reg["B"]) % 256
            pc += 1
        elif op == 0x3C:
            reg["A"] = (reg["A"] + 1) % 256
            pc += 1
        elif op == 0xD3:
            print("OUT:", reg["A"])
            with open("cpu_log.txt", "a") as file:
                file.write("OUT: " + str(reg["A"]) + "\n")
            pc += 2
        elif op == 0x76:
            print("HLT")
            break
        else:
            print("Unknown opcode:", hex(op))
            break

run()
print("Registers:", reg)

voice = pyttsx3.init()
voice.say("Register A is " + str(reg["A"]))
voice.runAndWait()
```
