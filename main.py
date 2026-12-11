import os


def main():
    name = os.listdir("/input")[0]
    in_path = "/input/" + name
    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    del data
    n = nums[0]
    m = nums[1]
    stem = os.path.splitext(name)[0]
    out_dir = "/output"
    try:
        os.mkdir(out_dir)
    except FileExistsError:
        pass
    out_path = "/output/" + stem + ".out"

    if n == 1:
        ans = 0
        with open(out_path, "w") as f:
            f.write("0\n")
        return
    if m < n - 1:
        with open(out_path, "w") as f:
            f.write("-1\n")
        return

    # C-level edge build: strided slices + zip run in C, no Python loop
    # over the edges. nums layout: [n, m, u0, v0, w0, u1, v1, w1, ...]
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    del nums
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    # Bind hot lists to locals once; the inner loop then pays no
    # attribute or closure lookup per find/union step.
    par = parent
    sz = size
    total = 0
    taken = 0
    need = n - 1

    for w, u, v in edges:
        # No u == v pre-check: a self-loop's two finds return the same
        # root, so the a == b check below skips it identically.
        # Inline find with path halving for u.
        a = u
        pa = par[a]
        while pa != a:
            par[a] = par[pa]
            a = pa
            pa = par[a]
        # Inline find with path halving for v.
        b = v
        pb = par[b]
        while pb != b:
            par[b] = par[pb]
            b = pb
            pb = par[b]
        if a == b:
            continue
        # Union by size (temp-variable swap: no tuple allocation).
        if sz[a] < sz[b]:
            t = a
            a = b
            b = t
        par[b] = a
        sz[a] += sz[b]
        total += w
        taken += 1
        if taken == need:
            break

    ans = total if taken == need else -1
    with open(out_path, "w") as f:
        f.write(f"{ans}\n")


if __name__ == "__main__":
    main()
