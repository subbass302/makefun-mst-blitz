from os import listdir


def main():
    name = listdir("/input")[0]
    nums = list(map(int, open("/input/" + name, "rb").read().split()))
    n = nums[0]
    if n <= 1:
        ans = 0
    else:
        end = 2 + 3 * nums[1]
        edges = sorted(zip(nums[4:end:3], nums[2:end:3], nums[3:end:3]))
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        target = n - 1
        for w, u, v in edges:
            if u == v:
                continue
            x = u
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            ru = x
            x = v
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            if ru == x:
                continue
            rv = x
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == target:
                break
        ans = total if taken == target else -1
    open("/output/" + name[:-3] + ".out", "w").write(str(ans) + "\n")


main()
