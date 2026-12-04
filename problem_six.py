def solution(A):
  A.sort()
  # given the context of the problem we should sort the list given the constraints on the variables
  count = 0

  for i in range(len(A) - 2):
    # we are going to add to i, so we are reducing the length of the range by two so we do not go out of bounds when we check the indexs above it
    # this loop will hold the position in the list of the first of the 3 numbers we will check to see if can be counted as triangles
    # this will be the first side of the triangle
    k = i + 2
    for j in range(i + 1, len(A) - 1):
      # we will start the loop one number above i and check up to the same number
      # this will be the second side of the triangle
      while k < len(A) and A[i] + A[j] > A[k]:
        k += 1

      count += k - j - 1
      # this will either add 0 or 1
  return count
  # we will return the total count we've calculated
