from PIL import Image

class Badapple:
    IMG_SZ = (43, 32)
    #IMG_SZ  = ( 86, 64)
    SCR_SZ  = (128, 64)
    OFFSET  = ( 21,  0)
    NFRAMES = 6172
    STEP    = 40

    def __init__(self, f):
        self.f = f

    def _basic_start_headers(self):
        self.f.write("#ifndef BADAPPLE_HPP\n#define BADAPPLE_HPP\n\n")
        self.f.write(f"const byte BA_FRMW = {self.IMG_SZ[0]:d}, BA_FRMH = {self.IMG_SZ[1]:d};\n")
        self.f.write(f"const byte BA_SCRW = {self.SCR_SZ[0]:d}, BA_SCRH = {self.SCR_SZ[1]:d};\n")
        self.f.write(f"const byte BA_OFFX = {self.OFFSET[0]:d}, BA_OFFY = {self.OFFSET[1]:d};\n")
        self.f.write(f"const int  BA_NFRS = {int(self.NFRAMES/self.STEP)+1};\n");

    def start_headers(self):
        self._basic_start_headers()
        self.f.write(f"const int  BA_NBTS = {int(self.IMG_SZ[0]*self.IMG_SZ[1]/8):d};\n")
        self.f.write("const byte BA_DATA[BA_NFRS][BA_NBTS] = {\n")

    def _basic_end_headers(self):
        self.f.write("\n#endif")

    def end_headers(self):
        self.f.write("};\n")
        self._basic_end_headers()

    def write_frame(self, fr):
        data = [int("".join(map(str, fr[i:i+8])), 2) for i in range(0, len(fr), 8)]
        self.f.write("\t{" + ','.join([str(i) for i in data]) + "},\n")

    @classmethod
    def import_frame(cls, fr, thr = 0):
        img = Image.open(f"frames/out{fr:04d}.jpg").resize(cls.IMG_SZ).convert("1")
        return [int(i>thr) for i in img.getdata()]

class Badapple_RLE(Badapple):
    def start_headers(self):
        self._basic_start_headers()
        self.f.write("const byte* BA_DATA[BA_NFRS] = {\n")

    def write_frame(self, fr):
        data = []
        for y in range(self.IMG_SZ[1]):
            line = fr[y*self.IMG_SZ[0]:(y+1)*self.IMG_SZ[0]]
            data.append(line[0])
            cur = line[0]
            count = 0
            for px in line:
                if px == cur:
                    count += 1
                    continue
                else:
                    data.append(count)
                    cur = px
                    count = 1
            data.append(count)
        self.f.write("\tnew byte[]{" + ','.join([str(i) for i in data]) + "},\n")

def main():
    with open("badapple_data.hpp", 'w') as f:
        ba = Badapple_RLE(f)
        ba.start_headers()
        for i in range(1, ba.NFRAMES, ba.STEP):
            ba.write_frame(ba.import_frame(i))
        ba.end_headers()

if __name__ == "__main__":
    main()
