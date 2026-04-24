import random as rnd
import time as tim
import matplotlib.pyplot as plt

class AvN:
    def __init__(self, key):
        self.key = key
        self.lft = None
        self.rgt = None
        self.hgt = 1

class AVL:
    def __init__(self):
        self.rot = None
    def hgt(self, nd):
        if nd is None:
            return 0
        return nd.hgt
    def upd(self, nd):
        nd.hgt = 1 + max(self.hgt(nd.lft), self.hgt(nd.rgt))
    def bal(self, nd):
        return self.hgt(nd.lft) - self.hgt(nd.rgt)
    def lrt(self, x):
        y = x.rgt
        x.rgt = y.lft
        y.lft = x
        self.upd(x)
        self.upd(y)
        return y
    def rrt(self, y):
        x = y.lft
        y.lft = x.rgt
        x.rgt = y
        self.upd(y)
        self.upd(x)
        return x
    def ins(self, nd, key):
        if nd is None:
            return AvN(key)
        if key < nd.key:
            nd.lft = self.ins(nd.lft, key)
        else:
            nd.rgt = self.ins(nd.rgt, key)
        self.upd(nd)
        b = self.bal(nd)
        if b > 1 and key < nd.lft.key:
            return self.rrt(nd)
        if b < -1 and key > nd.rgt.key:
            return self.lrt(nd)
        if b > 1 and key > nd.lft.key:
            nd.lft = self.lrt(nd.lft)
            return self.rrt(nd)
        if b < -1 and key < nd.rgt.key:
            nd.rgt = self.rrt(nd.rgt)
            return self.lrt(nd)
        return nd
    def mnd(self, nd):
        c = nd
        while c and c.lft:
            c = c.lft
        return c
    def dln(self, nd, key):
        if nd is None:
            return None
        if key < nd.key:
            nd.lft = self.dln(nd.lft, key)
        elif key > nd.key:
            nd.rgt = self.dln(nd.rgt, key)
        else:
            if nd.lft is None:
                return nd.rgt
            if nd.rgt is None:
                return nd.lft
            t = self.mnd(nd.rgt)
            nd.key = t.key
            nd.rgt = self.dln(nd.rgt, t.key)
        self.upd(nd)
        b = self.bal(nd)
        if b > 1 and self.bal(nd.lft) >= 0:
            return self.rrt(nd)
        if b > 1 and self.bal(nd.lft) < 0:
            nd.lft = self.lrt(nd.lft)
            return self.rrt(nd)
        if b < -1 and self.bal(nd.rgt) <= 0:
            return self.lrt(nd)
        if b < -1 and self.bal(nd.rgt) > 0:
            nd.rgt = self.rrt(nd.rgt)
            return self.lrt(nd)
        return nd
    def add(self, key):
        self.rot = self.ins(self.rot, key)
    def del_(self, key):
        self.rot = self.dln(self.rot, key)
    def fnd(self, key):
        c = self.rot
        while c:
            if key == c.key:
                return c
            if key < c.key:
                c = c.lft
            else:
                c = c.rgt
        return None
    def mnn(self):
        nd = self.mnd(self.rot)
        return None if nd is None else nd.key
    def mxx(self):
        c = self.rot
        while c and c.rgt:
            c = c.rgt
        if c is None:
            return None
        return c.key

class RbN:
    def __init__(self, key, col="red"):
        self.key = key
        self.col = col
        self.lft = None
        self.rgt = None
        self.par = None

class RBT:
    def __init__(self):
        self.nil = RbN(None, "blk")
        self.nil.lft = self.nil
        self.nil.rgt = self.nil
        self.rot = self.nil
    def lrt(self, x):
        y = x.rgt
        x.rgt = y.lft
        if y.lft != self.nil:
            y.lft.par = x
        y.par = x.par
        if x.par is None:
            self.rot = y
        elif x == x.par.lft:
            x.par.lft = y
        else:
            x.par.rgt = y
        y.lft = x
        x.par = y
    def rrt(self, y):
        x = y.lft
        y.lft = x.rgt
        if x.rgt != self.nil:
            x.rgt.par = y
        x.par = y.par
        if y.par is None:
            self.rot = x
        elif y == y.par.rgt:
            y.par.rgt = x
        else:
            y.par.lft = x
        x.rgt = y
        y.par = x
    def fix(self, nd):
        while nd != self.rot and nd.par.col == "red":
            if nd.par == nd.par.par.lft:
                u = nd.par.par.rgt
                if u.col == "red":
                    nd.par.col = "blk"
                    u.col = "blk"
                    nd.par.par.col = "red"
                    nd = nd.par.par
                else:
                    if nd == nd.par.rgt:
                        nd = nd.par
                        self.lrt(nd)
                    nd.par.col = "blk"
                    nd.par.par.col = "red"
                    self.rrt(nd.par.par)
            else:
                u = nd.par.par.lft
                if u.col == "red":
                    nd.par.col = "blk"
                    u.col = "blk"
                    nd.par.par.col = "red"
                    nd = nd.par.par
                else:
                    if nd == nd.par.lft:
                        nd = nd.par
                        self.rrt(nd)
                    nd.par.col = "blk"
                    nd.par.par.col = "red"
                    self.lrt(nd.par.par)
        self.rot.col = "blk"
    def add(self, key):
        nd = RbN(key)
        nd.lft = self.nil
        nd.rgt = self.nil
        p = None
        c = self.rot
        while c != self.nil:
            p = c
            if nd.key < c.key:
                c = c.lft
            else:
                c = c.rgt
        nd.par = p
        if p is None:
            self.rot = nd
        elif nd.key < p.key:
            p.lft = nd
        else:
            p.rgt = nd
        self.fix(nd)

    def fnd(self, key):
        c = self.rot
        while c != self.nil:
            if key == c.key:
                return c
            if key < c.key:
                c = c.lft
            else:
                c = c.rgt
        return self.nil

    def mnd(self, nd):
        c = nd
        while c.lft != self.nil:
            c = c.lft
        return c

    def trn(self, u, v):
        if u.par is None:
            self.rot = v
        elif u == u.par.lft:
            u.par.lft = v
        else:
            u.par.rgt = v
        v.par = u.par

    def dfx(self, x):
        while x != self.rot and x.col == "blk":
            if x == x.par.lft:
                w = x.par.rgt
                if w.col == "red":
                    w.col = "blk"
                    x.par.col = "red"
                    self.lrt(x.par)
                    w = x.par.rgt
                if w.lft.col == "blk" and w.rgt.col == "blk":
                    w.col = "red"
                    x = x.par
                else:
                    if w.rgt.col == "blk":
                        w.lft.col = "blk"
                        w.col = "red"
                        self.rrt(w)
                        w = x.par.rgt
                    w.col = x.par.col
                    x.par.col = "blk"
                    w.rgt.col = "blk"
                    self.lrt(x.par)
                    x = self.rot
            else:
                w = x.par.lft
                if w.col == "red":
                    w.col = "blk"
                    x.par.col = "red"
                    self.rrt(x.par)
                    w = x.par.lft
                if w.rgt.col == "blk" and w.lft.col == "blk":
                    w.col = "red"
                    x = x.par
                else:
                    if w.lft.col == "blk":
                        w.rgt.col = "blk"
                        w.col = "red"
                        self.lrt(w)
                        w = x.par.lft
                    w.col = x.par.col
                    x.par.col = "blk"
                    w.lft.col = "blk"
                    self.rrt(x.par)
                    x = self.rot
        x.col = "blk"

    def del_(self, key):
        z = self.fnd(key)
        if z == self.nil:
            return

        y = z
        y0 = y.col
        if z.lft == self.nil:
            x = z.rgt
            self.trn(z, z.rgt)
        elif z.rgt == self.nil:
            x = z.lft
            self.trn(z, z.lft)
        else:
            y = self.mnd(z.rgt)
            y0 = y.col
            x = y.rgt
            if y.par == z:
                x.par = y
            else:
                self.trn(y, y.rgt)
                y.rgt = z.rgt
                y.rgt.par = y
            self.trn(z, y)
            y.lft = z.lft
            y.lft.par = y
            y.col = z.col

        if y0 == "blk":
            self.dfx(x)

    def delete(self, key):
        self.del_(key)


def pxy(nd, nil, dep, st, mp):
    if nd is None or nd == nil:
        return
    pxy(nd.lft, nil, dep + 1, st, mp)
    x = st[0]
    y = -dep
    mp[id(nd)] = (x, y, nd)
    st[0] += 1
    pxy(nd.rgt, nil, dep + 1, st, mp)


def drw(ax, rot, nil, ttl, rbt=False):
    mp = {}
    st = [0]
    pxy(rot, nil, 0, st, mp)
    for _, (x, y, nd) in mp.items():
        if nd.lft is not None and nd.lft != nil:
            x2, y2, _ = mp[id(nd.lft)]
            ax.plot([x, x2], [y, y2], color="gray", linewidth=1)
        if nd.rgt is not None and nd.rgt != nil:
            x2, y2, _ = mp[id(nd.rgt)]
            ax.plot([x, x2], [y, y2], color="gray", linewidth=1)
    for _, (x, y, nd) in mp.items():
        fc = "#bde0fe"
        tc = "black"
        if rbt:
            if nd.col == "red":
                fc = "#ff6b6b"
                tc = "white"
            else:
                fc = "#222222"
                tc = "white"
        c = plt.Circle((x, y), 0.35, facecolor=fc, edgecolor="black")
        ax.add_patch(c)
        ax.text(x, y, str(nd.key), ha="center", va="center", color=tc, fontsize=10)
    ax.set_title(ttl)
    ax.set_aspect("equal")
    ax.axis("off")


def shw(avl, rbt):
    fig, axs = plt.subplots(1, 2, figsize=(11, 5))
    drw(axs[0], avl.rot, None, "AVL demo")
    drw(axs[1], rbt.rot, rbt.nil, "RBT demo", True)
    plt.tight_layout()
    plt.show()


def gen(num, lim):
    return [rnd.randint(1, lim) for _ in range(num)]
def tms(cls, arr):
    tr = cls()
    t0 = tim.perf_counter()
    for x in arr:
        tr.add(x)
    return tim.perf_counter() - t0
def pltg(siz, avl, rbt):
    plt.plot(siz, avl, marker="o", label="AVL")
    plt.plot(siz, rbt, marker="s", label="RBT")
    plt.xlabel("n")
    plt.ylabel("sec")
    plt.title("AVL и RBT")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()
def run():
    d = AVL()
    for x in [4, 5, 7, 2, 1, 3, 6]:
        d.add(x)
    a0 = "да" if d.fnd(3) else "нет"
    a1 = d.mnn()
    a2 = d.mxx()
    d.del_(5)
    a3 = "да" if d.fnd(5) else "нет"
    print(f"AVL demo: fnd3={a0}, min={a1}, max={a2}, fnd5_после_del={a3}")

    r = RBT()
    for x in [13, 8, 17, 1, 11, 15, 25, 6, 22, 27]:
        r.add(x)
    r0 = "да" if r.fnd(22) != r.nil else "нет"
    r1 = "да" if r.fnd(99) != r.nil else "нет"
    print(f"RBT demo: fnd22={r0}, fnd99={r1}")
    shw(d, r)

    siz = [1000, 3000, 5000, 8000, 12000]
    lim = 10**6
    avl = []
    rbt = []
    for n in siz:
        arr = gen(n, lim)
        avl.append(tms(AVL, arr))
        rbt.append(tms(RBT, arr))
        print(f"n={n:5d} avl={avl[-1]:.6f} rbt={rbt[-1]:.6f}")
    pltg(siz, avl, rbt)


if __name__ == "__main__":
    run()
