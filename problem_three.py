def solution(A):
    A.sort()
    is_triangle = 0
  # the default to return is that there is no triangle

    for i in range(len(A) - 2):
        if A[i] + A[i+1] > A[i+2] and A[i+1] + A[i+2] > A[i] and A[i+2] + A[i] > A[i+1]:
          # the conditions to be a triangle have been met
            is_triangle = 1
          # we change our variable to hold the value one, as there is a triangle, then we return it.
            return is_triangle

    return is_triangle
