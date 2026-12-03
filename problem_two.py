def solution(A):
  A.sort()
  a_len = len(A)

  top_three = A[a_len - 1] * A[a_len - 2] * A[a_len - 3]

  other_case = A[0] * A[1] * A[a_len - 1]

  return max(top_three, other_case)
