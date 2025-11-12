from PIL import Image

# Settings
NFRAMES = 6172
SCR_SZ  = (128, 64)
#IMG_SZ  = (43, 32)
IMG_SZ  = ( 86, 64)
OFFSET  = ((SCR_SZ[0]-IMG_SZ[0])//2, (SCR_SZ[1]-IMG_SZ[1])//2)
STEP    = 30

class Badapple_RAW:
    FNAME = "badapple_data_1_RAW.hpp"

    def __enter__(self, fname = None):
        fname = fname if fname else self.FNAME
        self.f = open(fname, 'w')
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.f.close()

    def _basic_start_headers(self):
        self.f.write("#ifndef BADAPPLE_DATA_HPP\n#define BADAPPLE_DATA_HPP\n\n")
        self.f.write(f"const byte BA_FRMW = {IMG_SZ[0]:d}, BA_FRMH = {IMG_SZ[1]:d};\n")
        self.f.write(f"const byte BA_SCRW = {SCR_SZ[0]:d}, BA_SCRH = {SCR_SZ[1]:d};\n")
        self.f.write(f"const byte BA_OFFX = {OFFSET[0]:d}, BA_OFFY = {OFFSET[1]:d};\n")
        self.f.write(f"const int  BA_NFRS = {int(NFRAMES/STEP)+1};\n");

    def _basic_end_headers(self):
        self.f.write("\n#endif")

    def start_headers(self):
        self._basic_start_headers()
        self.f.write(f"const int  BA_NBTS = {int(IMG_SZ[0]*IMG_SZ[1]/8):d};\n")
        self.f.write("const byte BA_DATA[BA_NFRS][BA_NBTS] = {\n")

    def end_headers(self):
        self.f.write("};\n")
        self._basic_end_headers()

    def write_frame(self, fr):
        data = [int("".join(map(str, fr[i:i+8])), 2) for i in range(0, len(fr), 8)]
        self.f.write("\t{" + ','.join([str(i) for i in data]) + "},\n")

    @classmethod
    def import_frame(cls, fr, thr = 0):
        img = Image.open(f"frames/out{fr:04d}.jpg").resize(IMG_SZ).convert("1")
        return [int(i>thr) for i in img.getdata()]

class Badapple_RLE(Badapple_RAW):
    FNAME = "badapple_data_2_RLE.hpp"

    def start_headers(self):
        self._basic_start_headers()
        self.f.write("const byte* BA_DATA[BA_NFRS] = {\n")

    def write_frame(self, fr):
        data = []
        for y in range(IMG_SZ[1]):
            line = fr[y*IMG_SZ[0]:(y+1)*IMG_SZ[0]]
            data.append(line[0])
            curr = line[0]
            count = 0
            for px in line:
                if px == curr:
                    count += 1
                    continue
                else:
                    data.append(count)
                    curr = px
                    count = 1
            data.append(count)
        self.f.write("\tnew byte[]{" + ','.join([str(i) for i in data]) + "},\n")

class Badapple_RLE_Frame(Badapple_RAW):
    FNAME = "badapple_data_3_RLE_Frame.hpp"

    def start_headers(self):
        self._basic_start_headers()
        self.f.write("const short int* BA_DATA[BA_NFRS] = {\n")

    def write_frame(self, fr):
        curr = fr[0]
        data = [curr]
        count = 1
        for i in range(1, len(fr)):
            if fr[i] == curr:
                count += 1
            else:
                data.append(count)
                count = 1
                curr = fr[i]
        data.append(count)
        self.f.write("\tnew short int[]{" + ','.join([str(i) for i in data]) + "},\n")

def main():
    with Badapple_RLE_Frame() as ba:
        ba.start_headers()
        for i in range(1, NFRAMES, STEP):
            ba.write_frame(ba.import_frame(i))
        ba.end_headers()

if __name__ == "__main__":
    main()
