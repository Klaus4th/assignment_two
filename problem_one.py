def solution(A):
    N = len(A)
    
  # because we will immediately check if there are any elements in the array, if there are elements there will be at least one element.
    if N == 0:
        return 0
      # if there are no elements in the array, you know that there are no distinct or unique elements so yeah
    distinct_element = 1
    for i in range(1, N):
      # we will loop through the whole list and for each element in the list see if any of the elements before it are the same number
      # if there are no prior duplicates, we will add a number to our distinct_element variable which tracks the total number of unique elements
        j = 0
        while j < i:
            if A[i] == A[j]:
              # if the an element before element i is the same as element i, we will end the for loop and move on to the next number
              # because this number is not unique
                break
            j +=1
          #if the el
        
        if i == j:
            distinct_element += 1
          # we add one because we have again reached the number in the list and no prior elements matched it

    return distinct_element
  # we send back the total number of unique elements
