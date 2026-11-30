import hashlib,sys,pathlib
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else "evidence")
for p in sorted(root.rglob("*")):
    if p.is_file():
        print(hashlib.sha256(p.read_bytes()).hexdigest(),p)
