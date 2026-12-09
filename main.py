import os


def main():
    fn = os.listdir('/input')[0]
    data = open('/input/' + fn, 'rb').read()
    trans = b'1' * 10 + b'0' + b'1' * 24 + b'0' + b'1' * 220
    find = data.find
    pos = find(10)
    t = int(data[:pos])
    pos += 1
    out = []
    append = out.append
    cj = None
    for _ in range(t):
        sp = find(32, pos)
        nl = find(10, sp)
        r = int(data[pos:sp])
        c = int(data[sp + 1:nl])
        start = nl + 1
        w = c + 1
        size = r * w
        end = start + size
        pos = end
        s = find(83, start, end) - start
        e = find(69, start, end) - start
        diff = abs(s - e)
        if diff == 1 or diff == w:
            append('1')
            continue
        sr, sc = divmod(s, w)
        er, ec = divmod(e, w)
        dr = abs(sr - er)
        dc = abs(sc - ec)
        md = dr + dc
        if size >= 2500 and md >= 15:
            sr_s = w if er > sr else -w
            sc_s = 1 if ec > sc else -1
            cur = start + s
            rr = dr
            cc = dc
            while rr or cc:
                if cc >= rr:
                    if data[cur + sc_s] != 35:
                        cur += sc_s
                        cc -= 1
                    elif rr and data[cur + sr_s] != 35:
                        cur += sr_s
                        rr -= 1
                    else:
                        break
                elif data[cur + sr_s] != 35:
                    cur += sr_s
                    rr -= 1
                elif cc and data[cur + sc_s] != 35:
                    cur += sc_s
                    cc -= 1
                else:
                    break
            else:
                append(str(md))
                continue
        top = size - 1
        f1 = 1 << (top - s)
        f2 = 1 << (top - e)
        om = int(data[start:end].translate(trans), 2)
        rem = om ^ f1 ^ f2
        steps = 0
        if md & 1:
            f1 = ((f1 >> w) | (f1 >> 1) | (f1 << 1) | (f1 << w)) & rem
            if not f1:
                append('-1')
                continue
            rem ^= f1
            steps = 1
        ans = -1
        lim = 20 if size >= 1500 else 0
        while True:
            f1 = ((f1 >> w) | (f1 >> 1) | (f1 << 1) | (f1 << w)) & rem
            if not f1:
                break
            f2 = ((f2 >> w) | (f2 >> 1) | (f2 << 1) | (f2 << w)) & rem
            if not f2:
                break
            steps += 2
            if steps >= md and (f1 & f2):
                ans = steps
                break
            rem ^= f1 | f2
            if lim and steps >= lim:
                lim = 180 if lim == 20 else 0
                if f1.bit_count() + f2.bit_count() <= (12 if (cj or not lim) else 6):
                    vw = om ^ (om & ((om << w) | (om >> w)))
                    hw = om ^ (om & ((om << 1) | (om >> 1)))
                    if (vw | hw).bit_count() * 5 >= om.bit_count() * 4:
                        if cj is None:
                            import sys
                            sys.path.insert(0, os.path.dirname(__file__) or '.')
                            from corridor import solve as cj
                        res = cj(data, start, end, r, c, w, s, e)
                        if res != -2:
                            ans = res
                            break
        append(str(ans))
    out_name = (fn[:-3] if fn.endswith('.in') else fn) + '.out'
    open('/output/' + out_name, 'wb').write(('\n'.join(out) + '\n').encode())


if __name__ == '__main__':
    main()
