import sys
import os
import imagehash
from PIL import Image
import filecmp

if len(sys.argv) < 3:
    print("args are directory and image")

want_hash = [(f, imagehash.average_hash(Image.open(f))) for f in sys.argv[2:]]
# want_hash = sys.argv[3:]

dir_ = sys.argv[1]
for i in os.listdir(dir_):
    if i.endswith(".mp4") or i.endswith(".gif"):
        continue

    i = os.path.join(dir_, i)

    # for f in want_hash:
    #     if filecmp.cmp(i, f, shallow=False):
    #         print(f"{i} is similar to {f}")

    got = imagehash.average_hash(Image.open(i))
    for n, h in want_hash:
        if got - h < 3:
            print(f"{i} is similar to {n}")
            break
