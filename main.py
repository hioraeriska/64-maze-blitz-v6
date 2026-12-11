import os

TAB = bytes.maketrans(b"#.\nSE", b"01011")


def solve(R, C, seg):
    if C & 1:
        seg = seg.replace(b"\n", b"##")
        W = C + 2
    else:
        W = C + 1
    s = seg.find(b"S")
    e = seg.find(b"E")
    if s < e:
        s, e = e, s  # source = higher index: low bit in mirrored boards
    sr, sc = divmod(s, W)
    er, ec = divmod(e, W)
    man = abs(sr - er) + abs(sc - ec)
    if man == 1:
        return 1
    t = seg.translate(TAB)
    ta, tb = t[0::2], t[1::2]
    A, B = int(ta, 2), int(tb, 2)
    la, lb = len(ta), len(tb)
    L = la if la > lb else lb
    A <<= L - la
    B <<= L - lb
    m = (W - 1) // 2
    mp = m + 1
    gpos = L - 1 - e // 2
    goal = 1 << gpos
    f = 1 << (L - 1 - s // 2)
    gin = (e & 1) == (s & 1)  # goal reached on even steps iff same colour
    even = not s & 1
    if even:
        freeX, freeY = A ^ f, B
    else:
        freeX, freeY = B ^ f, A
    dist = rounds = off = coldX = coldY = 0
    while f:
        if even:
            y = (f | (f << 1) | (f >> m) | (f << mp)) & freeY
            freeY ^= y
            f = (y | (y >> 1) | (y << m) | (y >> mp)) & freeX
            freeX ^= f
        else:
            y = (f | (f >> 1) | (f << m) | (f >> mp)) & freeY
            freeY ^= y
            f = (y | (y << 1) | (y >> m) | (y << mp)) & freeX
            freeX ^= f
        dist += 2
        rounds += 1
        if dist >= man:
            if gin:
                if f & goal:
                    return dist
            elif y & goal:
                return dist - 1
            break
        if rounds & 3 == 0:
            low = (f & -f).bit_length() - 1
            if off and low < 512:
                freeX = (freeX << off) | coldX
                freeY = (freeY << off) | coldY
                f <<= off
                goal = 1 << gpos
                off = coldX = coldY = 0
            elif rounds & 15 == 0:
                sh = low - 1024
                if sh > 0:
                    mask = (1 << sh) - 1
                    coldX |= (freeX & mask) << off
                    coldY |= (freeY & mask) << off
                    freeX >>= sh
                    freeY >>= sh
                    f >>= sh
                    off += sh
                    goal = (1 << (gpos - off)) if gpos >= off else 0
    else:
        return -1
    while f:
        if even:
            y = (f | (f << 1) | (f >> m) | (f << mp)) & freeY
            freeY ^= y
            dist += 1
            if not gin and y & goal:
                return dist
            f = (y | (y >> 1) | (y << m) | (y >> mp)) & freeX
            freeX ^= f
            dist += 1
            if gin and f & goal:
                return dist
        else:
            y = (f | (f >> 1) | (f << m) | (f >> mp)) & freeY
            freeY ^= y
            dist += 1
            if not gin and y & goal:
                return dist
            f = (y | (y << 1) | (y >> m) | (y << mp)) & freeX
            freeX ^= f
            dist += 1
            if gin and f & goal:
                return dist
        rounds += 1
        if rounds & 3 == 0:
            low = (f & -f).bit_length() - 1
            if off and low < 512:
                freeX = (freeX << off) | coldX
                freeY = (freeY << off) | coldY
                f <<= off
                goal = 1 << gpos
                off = coldX = coldY = 0
            elif rounds & 15 == 0:
                sh = low - 1024
                if sh > 0:
                    mask = (1 << sh) - 1
                    coldX |= (freeX & mask) << off
                    coldY |= (freeY & mask) << off
                    freeX >>= sh
                    freeY >>= sh
                    f >>= sh
                    off += sh
                    goal = (1 << (gpos - off)) if gpos >= off else 0
    return -1


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [n for n in os.listdir(inp) if n.endswith(".in")][0]
    fd = os.open(inp + "/" + name, os.O_RDONLY)
    data = os.read(fd, 1 << 21)
    os.close(fd)
    pos = data.find(b"\n") + 1
    T = int(data[:pos - 1])
    ans = []
    for _ in range(T):
        e = data.find(b"\n", pos)
        R, C = map(int, data[pos:e].split())
        pos = e + 1
        n = R * (C + 1)
        ans.append(str(solve(R, C, data[pos:pos + n])))
        pos += n
    fd = os.open(out + "/" + name[:-3] + ".out",
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(fd, ("\n".join(ans) + "\n").encode())
    os.close(fd)
    os._exit(0)


main()
