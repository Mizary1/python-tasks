import sys

def generate_path(n, m):
    if n <= 0 or m <= 1:
        return ''
    
    path = ''
    pos = 0
    visited = set()
    
    while pos not in visited:
        visited.add(pos)
        path += str(pos + 1)
        pos = (pos + m - 1) % n
    
    return path

if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) != 4:
        print("Usage: python task1.py n1 m1 n2 m2")
        sys.exit(1)
    
    n1 = int(args[0])
    m1 = int(args[1])
    n2 = int(args[2])
    m2 = int(args[3])
    
    path1 = generate_path(n1, m1)
    path2 = generate_path(n2, m2)
    
    print(path1 + path2)