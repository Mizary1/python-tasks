import sys
from typing import List

def read_numbers(filename: str) -> List[int]:
    numbers = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                numbers.append(int(line))
    
    if not numbers:
        sys.exit(1)
    
    return numbers

def min_moves_to_equal(nums: List[int], max_moves: int = 20) -> int:
    if not nums:
        return 0
    
    min_val = min(nums)
    max_val = max(nums)
    
    if min_val == max_val:
        return 0
    
    best_moves = float('inf')
    
    for target in range(min_val, max_val + 1):
        moves = sum(abs(num - target) for num in nums)
        if moves < best_moves:
            best_moves = moves
    
    if best_moves <= max_moves:
        return best_moves
    else:
        return -1

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)
    
    input_file = sys.argv[1]
    nums = read_numbers(input_file)
    
    result = min_moves_to_equal(nums, max_moves=20)
    
    if result == -1:
        print("Невозможно за 20 ходов")
    else:
        print(result)