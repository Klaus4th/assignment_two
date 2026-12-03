def solution(A):
  left = 0 
  right = len(A) - 1 
  count = 0 
  while left <= right:
    left_abs = abs(A[left]) 
    right_abs = abs(A[right]) 


    if left_abs > right_abs:
      current = left_abs     
    else:
      current = right_abs
    count += 1
    while left <= right and abs(A[left]) == current:
      left += 1
    while left <= right and abs(A[right]) == current:
      right -= 1


  return count
