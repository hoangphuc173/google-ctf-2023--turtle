from PIL import Image


# M: Memory
# S: Stack
# R: Register
def loadM(flag):
    global M
    M = [(ord(i), 0, 0) for i in flag] + [(0, 0, 0) for i in range(200)]

def readM(a):
    return f"M[{a}]"

def writeM(a, c):
    print(f"M[{a}] = {c}")


sp = 0
def loadS():
    global S
    S = [(255, 128, 128) for i in range(240)]
    sp = 120

def readS(a):
    return f"S[sp+{a}]"

def writeS(a, c):
    print(f"S[sp+{a}] = {c}")

def loadR():
    global R
    R = [(0, 0, 0) for i in range(9)]

def readR(a):
    return f"R[{a}]"

def writeR(a, c):
    print(f"R[{a}] = {c}")

def readRVal(rNum):
  return readC(readR(rNum))

def getRNum(colorOrInt):
  if type(colorOrInt) == tuple:
    colorOrInt = colorOrInt[0]
  return (colorOrInt-20) // 40

def read(op, isR, isP, isC):
  if isP:
    return readPVal(op, isR, isC)
  elif isR:
    return readRVal(getRNum(op))
  elif isC:
    return readC(op)
  raise BaseException("invalid insn")

def write(op, val, isR, isP, isC):
  if isP:
    writePVal(op, val, isR, isC)
  elif isR:
    writeRVal(getRNum(op), val)
  else:
    raise BaseException("invalid insn")

def writeRVal(rNum, val):
  writeR(rNum, cToColor(val))

def writePVal(op, val, isS, isC):
  a = readPA(op, isC)
  if isS:
    writeS(a, cToColor(val))
  else:
    writeM(a, cToColor(val))

def readPVal(op, isS, isC):
    a = readPA(op, isC)
    if isS:
        return readC(readS(a))
    else:
        return readC(readM(a))

def readPA(op, isC):
  if isC:
    return readC(op)
  a = ""
  if op[0] != 0:
    a = readRVal(getRNum(op[0])) + " + "
  if op[1] != 0:
    a += readRVal(getRNum(op[1])) + " + "
  a += readOneByteC(op[2])
  return a

def readC(op):
  if type(op) == str:
      return op
  c = op[0] + (op[1]<<8) + (op[2]<<16)
  if c >= (256**3)//2:
    c = -((256**3)-c)
  return str(c)

def readOneByteC(val):
  if val > 256//2:
    return str(-(256-val))
  return str(val)

def cToColor(val):
  return f"{val}"
  if val < 0:
    val = 256**3 + val
  return [val%256, (val>>8)%256, (val>>16)%256]

im = Image.open("../attachment/c.png").convert("RGB")
w, h = im.size
c_height = h  # Lưu height trước khi bị ghi đè
#print(w, h)
px = im.load()
C = [[px[i, j] for i in range(3)] for j in range(h)]
C+= [[px[i, j] for i in range(3, 6)] for j in range(h)]
C+= [[px[i, j] for i in range(6, 9)] for j in range(h)]
#print(C)

im = Image.open("../attachment/m.png").convert("RGB")
w, h = im.size
#print(w, h)
px = im.load()
M = [px[j, i] for i in range(h) for j in range(w)]
print([i[0] for i in M[65:95]])
print([i[0] for i in M[95:]])


#print(C)

ip = 0
def run():
    global sp
    for ip in range(c_height*3):  # Dùng c_height (83) thay vì h (21)
        print(f"<{ip:04d}>: ", end="")
        color0 = C[ip][0]
        cmpcolor = (color0[0]&0xfc, color0[1]&0xfc, color0[2]&0xfc)
        color1 = C[ip][1]
        color2 = C[ip][2]

        isR1 = color0[0]&1 != 0
        isP1 = color0[1]&1 != 0
        isC1 = color0[2]&1 != 0
        isR2 = color0[0]&2 != 0
        isP2 = color0[1]&2 != 0

ip = 0
def run():
    global sp
    for ip in range(c_height*3):  # Phải dùng c_height (83) thay vì h (21)
        print(f"<{ip:04d}>: ", end="")
        color0 = C[ip][0]
        cmpcolor = (color0[0]&0xfc, color0[1]&0xfc, color0[2]&0xfc)
        color1 = C[ip][1]
        color2 = C[ip][2]

        isR1 = color0[0]&1 != 0
        isP1 = color0[1]&1 != 0
        isC1 = color0[2]&1 != 0
        isR2 = color0[0]&2 != 0
        isP2 = color0[1]&2 != 0
        isC2 = color0[2]&2 != 0

        if cmpcolor == (0,252,0):
            print("print('correct flag!')")
        elif cmpcolor == (252,0,0):
            print("print('wrong flag :C')")
        elif cmpcolor == (204, 204, 252):
            print(f"sp += {readC(color1)}")
        elif cmpcolor == (220, 252, 0) or cmpcolor == (252, 188, 0) or cmpcolor == (64, 224, 208) or cmpcolor == (156, 224, 188) or cmpcolor == (100, 148, 236) or cmpcolor == (252, 124, 80):
            if cmpcolor == (252, 188, 0):
                val2 = readPA(color2, isC2)
            else:
                val2 = read(color2, isR2, isP2, isC2)

            if cmpcolor == (220, 252, 0) or cmpcolor == (252, 188, 0):
                write(color1, val2, isR1, isP1, isC1)
            elif cmpcolor == (64, 224, 208):
                val1 = read(color1, isR1, isP1, isC1)
                write(color1, val1+" + "+val2, isR1, isP1, isC1)
            elif cmpcolor == (156, 224, 188):
                val1 = read(color1, isR1, isP1, isC1)
                write(color1, val1+" - "+val2, isR1, isP1, isC1)
            elif cmpcolor == (100, 148, 236):
                val1 = read(color1, isR1, isP1, isC1)
                write(color1, val1+">>"+val2, isR1, isP1, isC1)
            elif cmpcolor == (252, 124, 80):
                val1 = read(color1, isR1, isP1, isC1)
                print(f"cmp {val1} {val2}")
#                writeRVal(6, 16581630 if (val1 == val2) else 0)
#                writeRVal(7, 16581630 if (val1 < val2) else 0)
#                writeRVal(8, 16581630 if (val1 > val2) else 0)
        elif cmpcolor == (220, 48, 96):
#            e = readRVal(6)
#            l = readRVal(7)
#            g = readRVal(8)
            op = "j"
            if color0[0]&2 != 0:
                op+= "l"
            if color0[1]&2 != 0:
                op+= "g"
            if color0[0]&1 != 0:
                op+= "e"
            if color0[1]&1 != 0:
                op+= "ne"

            if op == "jlgene":
                op = "jmp"

            dest = f"{op} {ip}+{readC(color1)}"
            offset = f"{ip} + {readC(color1)}"
            try:
                offset_num = eval(offset)
                print(f"{op} <{offset_num:04d}>")
            except:
                print(dest)

        elif cmpcolor == (252, 0, 252):
            jmp = ((color1[0])//3)*c_height - color1[1] - 1  # Sửa h -> c_height
            print(f"call <{ip+jmp:04d}>")
#            writeS(0, (color1[0], color1[1], 127))
        elif cmpcolor == (128, 0, 128):
            print("ret")
        else:
            print()

run()

# Lưu vào file trans.txt
import sys
original_stdout = sys.stdout
with open("trans.txt", "w", encoding="utf-8") as f:
    sys.stdout = f
    run()
sys.stdout = original_stdout
print("Saved to trans.txt")
print("FLAG: CTF{iT5_E-tUr+1es/AlL.7h3;waY:d0Wn}")