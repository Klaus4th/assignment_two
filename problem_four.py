def solution(A):
  A.sort()
  left = 0 
  # we start the left end of our check at the start of the list
  right = len(A) - 1 
  # we start the right end of our check at the end of the list
  count = 0 
  # we initalize the count to be 0 and we will raise it for each unique distinct value we find
  while left <= right:
    left_abs = abs(A[left]) 
    right_abs = abs(A[right]) 
# these two are the absolute values from the start and end of our search range we initially defined above

    if left_abs > right_abs:
      current = left_abs     
      #if the absolute value of the leftmost side of our search is larger, we will next count from there
    else:
      current = right_abs
      # and vice versa (from line 15 following if left_abs > right_abs:)
    count += 1
    # below we will shift the range of our search and bring the search towards the center
    while left <= right and abs(A[left]) == current:
      left += 1
    while left <= right and abs(A[right]) == current:
      right -= 1


  return count
  # the count will now hold the number of unique absolute values so we will return it.
