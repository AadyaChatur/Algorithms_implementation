## This is the implementation of insertion sort 


def insertion_sort(A,n):
    for i in range(1,n):
        key = A[i]
        j = i-1

        while j >= 0 and A[j] > key:
            A[j+1] = A[j]
            j -= 1
        A[j+1] = key
    return A 

def main():
    array = list(map(int,input("Enter the arry elements you wanna sort").split( )))
    n = len(array)
    sorted_output = insertion_sort(array , n)
    print(f"your array before sorting is {array} and after sorting is {sorted_output} ")

main()
