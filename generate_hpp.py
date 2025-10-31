from PIL import Image

#SZ = (43, 32)
SZ = (86, 64)   # converted image size
NF = 6172       # number of frames in original animation (numbering starts at 1)
FP = 4          # reduction factor in frame number
SC = (128, 64)  # screen resolution (width, height)

def import_frame(fr, thr = 0):
    img = Image.open(f"frames/out{fr:04d}.jpg")
    img = img.resize(SZ)
    img = img.convert("1")
    return [int(i>thr) for i in img.getdata()]

def convert_raw(fr):
    return [int("".join(map(str, fr[i:i+8])), 2) for i in range(0, len(fr), 8)]

def main():
    offx, offy = int((SC[0]-SZ[0]) / 2), int((SC[1]-SZ[1]) / 2)
    f = open("badapple_data1.hpp", 'w')
    f.write("#ifndef BADAPPLE_HPP\n#define BADAPPLE_HPP\n\n")
    f.write(f"const byte BA_SCRW = {SC[0]:d}, BA_SCRH = {SC[1]:d};\n")
    f.write(f"const byte BA_FRMW = {SZ[0]:d}, BA_FRMH = {SZ[1]:d};\n")
    f.write(f"const byte BA_OFFX = {offx:d}, BA_OFFY = {offy:d};\n")
    f.write(f"const int BA_NFRS = {int(NF/FP)+1}, BA_NBTS = {int(SZ[0]*SZ[1]/8):d};\n")
    f.write("const byte BA_DATA[BA_NFRS][BA_NBTS] = {\n")

    for i in range(1, NF+1, FP):
        frame = convert_raw(import_frame(i))
        f.write("\t{" + ','.join([str(i) for i in frame]) + "},\n")

    f.write("};\n\n#endif")

if __name__ == "__main__":
    main()
