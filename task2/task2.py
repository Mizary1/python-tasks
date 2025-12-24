import sys

def is_inside_ellipse(px, py, cx, cy, rx, ry):
    value = (px - cx) ** 2 / rx ** 2 + (py - cy) ** 2 / ry ** 2
    
    if abs(value - 1.0) < 1e-9:
        return 0
    elif value < 1.0:
        return 1
    else:
        return 2

def read_ellipse_params(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    
    if len(lines) != 2:
        sys.exit(1)
    
    cx, cy = map(float, lines[0].split())
    rx, ry = map(float, lines[1].split())
    
    if rx <= 0 or ry <= 0:
        sys.exit(1)
    
    return cx, cy, rx, ry

def read_points(filename):
    points = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                x, y = map(float, line.split())
                points.append((x, y))
    
    if not points:
        sys.exit(1)
    
    return points

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(1)
    
    ellipse_file = sys.argv[1]
    points_file = sys.argv[2]
    
    cx, cy, rx, ry = read_ellipse_params(ellipse_file)
    points = read_points(points_file)
    
    for px, py in points:
        result = is_inside_ellipse(px, py, cx, cy, rx, ry)
        print(result)