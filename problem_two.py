def solution(A):
  A.sort()
  # we sort the list in ascending order to make our operations easier
  a_len = len(A)

  top_three = A[a_len - 1] * A[a_len - 2] * A[a_len - 3]
# this will be the three largest numbers in the list multiplied by one another
  other_case = A[0] * A[1] * A[a_len - 1]
  # this will be the 2 lowest numbers in the list, but could have a high absolute value so multiplied by each other
  # and multiplied then by the largest number in the list

  return max(top_three, other_case)
# one of these 2 pairs will be the largest triplet we can make from the list, we will return whichever is larger
