TC = b'.' * 10 + b'#' + b'.' * 24 + b'#' + b'.' * 220
M128 = (1 << 128) - 1


def solve(data, start, end, r, c, w, s, e):
    pad = b'#' * w
    buf = pad + data[start:end].translate(TC) + pad
    tr = r + 2
    tpad = b'#' * tr
    tbuf = tpad + b''.join(buf[col::w] for col in range(c)) + tpad
    sr, sc = divmod(s, w)
    er, ec = divmod(e, w)
    s0 = (sr + 1) * w + sc
    e0 = (er + 1) * w + ec
    te0 = (ec + 1) * tr + er + 1
    bf, brf = buf.find, buf.rfind
    tf, trf = tbuf.find, tbuf.rfind
    INF = 1000000
    best = INF
    dist = {s0: 0}
    dget = dist.get
    buckets = [[] for _ in range(128)]
    buckets[0].append(s0 << 3)
    active = 1
    m128 = M128
    d = pops = 0
    while active:
        slot = d & 127
        if not (active >> slot) & 1:
            rot = ((active >> slot) | (active << (128 - slot))) & m128
            d += (rot & -rot).bit_length() - 1
            if d >= best:
                return best
            slot = d & 127
        q = buckets[slot]
        buckets[slot] = []
        active ^= 1 << slot
        for item in q:
            u = item >> 3
            if dist[u] != d:
                continue
            ldir = item & 7
            pops += 1
            if pops > 600:
                return -2
            if ldir != 2 and buf[u + 1] == 46:
                lim = bf(35, u + 1)
                up = bf(46, u + 1 - w, lim - w)
                dn = bf(46, u + 1 + w, lim + w)
                v = lim - 1
                if up != -1 and up + w < v:
                    v = up + w
                if dn != -1 and dn - w < v:
                    v = dn - w
                if u < e0 <= v:
                    if d + e0 - u < best:
                        best = d + e0 - u
                elif up != -1 or dn != -1:
                    nd = d + v - u
                    if nd < best and nd < dget(v, INF):
                        dist[v] = nd
                        ns = nd & 127
                        buckets[ns].append((v << 3) | 1)
                        active |= 1 << ns
            if ldir != 1 and buf[u - 1] == 46:
                lim = brf(35, u - w, u)
                up = brf(46, lim + 1 - w, u - w)
                dn = brf(46, lim + 1 + w, u + w)
                v = lim + 1
                if up != -1 and up + w > v:
                    v = up + w
                if dn != -1 and dn - w > v:
                    v = dn - w
                if v <= e0 < u:
                    if d + u - e0 < best:
                        best = d + u - e0
                elif up != -1 or dn != -1:
                    nd = d + u - v
                    if nd < best and nd < dget(v, INF):
                        dist[v] = nd
                        ns = nd & 127
                        buckets[ns].append((v << 3) | 2)
                        active |= 1 << ns
            hd = ldir != 4 and buf[u + w] == 46
            hu = ldir != 3 and buf[u - w] == 46
            if hd or hu:
                ur, uc = divmod(u, w)
                tu = (uc + 1) * tr + ur
                if hd:
                    lim = tf(35, tu + 1)
                    lf = tf(46, tu + 1 - tr, lim - tr)
                    rt = tf(46, tu + 1 + tr, lim + tr)
                    tv = lim - 1
                    if lf != -1 and lf + tr < tv:
                        tv = lf + tr
                    if rt != -1 and rt - tr < tv:
                        tv = rt - tr
                    if tu < te0 <= tv:
                        if d + te0 - tu < best:
                            best = d + te0 - tu
                    elif lf != -1 or rt != -1:
                        delta = tv - tu
                        nd = d + delta
                        v = u + delta * w
                        if nd < best and nd < dget(v, INF):
                            dist[v] = nd
                            ns = nd & 127
                            buckets[ns].append((v << 3) | 3)
                            active |= 1 << ns
                if hu:
                    lim = trf(35, tu - tr, tu)
                    lf = trf(46, lim + 1 - tr, tu - tr)
                    rt = trf(46, lim + 1 + tr, tu + tr)
                    tv = lim + 1
                    if lf != -1 and lf + tr > tv:
                        tv = lf + tr
                    if rt != -1 and rt - tr > tv:
                        tv = rt - tr
                    if tv <= te0 < tu:
                        if d + tu - te0 < best:
                            best = d + tu - te0
                    elif lf != -1 or rt != -1:
                        delta = tu - tv
                        nd = d + delta
                        v = u - delta * w
                        if nd < best and nd < dget(v, INF):
                            dist[v] = nd
                            ns = nd & 127
                            buckets[ns].append((v << 3) | 4)
                            active |= 1 << ns
        d += 1
        if d >= best:
            return best
    return best if best < INF else -1
