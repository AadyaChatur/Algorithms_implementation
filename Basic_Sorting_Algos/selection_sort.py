## This code implementes selection sort 


def selection_sort(A,n):
    for i in range(n):
        i_min = i
        for j in range(i+1,n):
            if A[j] < A[i_min]:
                i_min = j
        A[i] , A[i_min] = A[i_min] , A[i]
    return A

def main():
    array = list(map(int,input("Enter the arry elements you wanna sort").split( )))
    n = len(array)
    sorted_output = selection_sort(array , n)
    print(f"your array before sorting is {array} and after sorting is {sorted_output} ")

main()  
