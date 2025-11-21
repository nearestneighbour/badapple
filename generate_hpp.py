from PIL import Image

# Settings
NFRAMES = 6172
SCR_SZ  = (128, 64)
#IMG_SZ  = (43, 32)
IMG_SZ  = ( 86, 64)
OFFSET  = ((SCR_SZ[0]-IMG_SZ[0])//2, (SCR_SZ[1]-IMG_SZ[1])//2)
STEP    = 1

class Badapple:
    def __init__(self, fname = "", headers = True):
        self.fname = fname if fname else self.FNAME
        self.headers = headers

    def start_headers(self):
        self.f.write("#ifndef BADAPPLE_DATA_HPP\n#define BADAPPLE_DATA_HPP\n\n")
        self.f.write(f"const byte BA_FRMW = {IMG_SZ[0]:d}, BA_FRMH = {IMG_SZ[1]:d};\n")
        self.f.write(f"const byte BA_SCRW = {SCR_SZ[0]:d}, BA_SCRH = {SCR_SZ[1]:d};\n")
        self.f.write(f"const byte BA_OFFX = {OFFSET[0]:d}, BA_OFFY = {OFFSET[1]:d};\n")
        self.f.write(f"const short int BA_NFRS = {int(NFRAMES/STEP)+1};\n");

    def end_headers(self):
        self.f.write("};\n\n#endif")

    def __enter__(self):
        self.f = open(self.fname, 'w')
        if self.headers:
            self.start_headers()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if self.headers:
            self.end_headers()
        self.f.close()

    def write_frame(self, fr):
        raise NotImplementedError("Method not implemented in abstract parent class")

    def write_frames(self, it, loadfn = None):
        loadfn = loadfn if loadfn else self.import_frame
        for i in it:
            self.write_frame(loadfn(i))

    @classmethod
    def import_frame(cls, fr, thr = 0.5):
        img = Image.open(f"frames/out{fr:04d}.jpg").resize(IMG_SZ).convert("1")
        return [int(i>thr) for i in img.getdata()]

class Badapple_RAW(Badapple):
    FNAME = "badapple_data_1_RAW.hpp"

    def start_headers(self):
        super().start_headers()
        self.f.write(f"const int  BA_NBTS = {int(IMG_SZ[0]*IMG_SZ[1]/8):d};\n")
        self.f.write("const byte BA_DATA[BA_NFRS][BA_NBTS] = {\n")

    def write_frame(self, fr):
        data = [int("".join(map(str, fr[i:i+8])), 2) for i in range(0, len(fr), 8)]
        self.f.write("\t{" + ','.join([str(i) for i in data]) + "},\n")

class Badapple_RLE(Badapple):
    FNAME = "badapple_data_2_RLE.hpp"

    def start_headers(self):
        super().start_headers()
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

class Badapple_RLE_Frame(Badapple):
    FNAME = "badapple_data_3_RLE_Frame.hpp"

    def start_headers(self):
        super().start_headers()
        self.f.write("const short int* BA_DATA[BA_NFRS] = {\n")

    def write_frame(self, fr):
        curr = fr[0]
        data = [curr]
        count = 0
        for i in fr:
            if i == curr:
                count += 1
            else:
                data.append(count)
                count = 1
                curr = i
        data.append(count)
        self.f.write("\tnew short int[]{" + ','.join([str(i) for i in data]) + "},\n")

class Badapple_RLE_Full(Badapple):
    FNAME = "badapple_data_4_RLE_Full.hpp"

    def write_frame(self, fr):
        raise NotImplementedError("Use Badapple_RLE_Full.write_frames() instead")

    def write_frames(self, it, loadfn = None, write = True, bits = 8):
        loadfn = loadfn if loadfn else self.import_frame
        curr = loadfn(it[0])[0]
        data = [curr]
        count = 0
        for i in it:
            fr = loadfn(i)
            for j in fr:
                if j == curr:
                    count += 1
                    if count == 2**bits-1:
                        data += [count, 0]
                        count = 0
                else:
                    data.append(count)
                    count = 1
                    curr = j
        if write:
            self.f.write(f"const byte BA_DATA[{len(data)}] = {{\n")
            self.f.write(','.join([str(i) for i in data]))
        return data

def main():
    with Badapple_RLE_Full() as ba:
        ba.write_frames(range(1, NFRAMES, STEP))

if __name__ == "__main__":
    main()
