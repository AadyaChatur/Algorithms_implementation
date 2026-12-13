## this is the bubble sort implementation in python 

def bubble_sort(A,n):
    for i in range(n-1):
        swapped = False
        for j in range(n-i-1):
            if A[j] >A[j+1]:
                A[j] , A[j+1] = A[j+1] , A[j]28
                swapped = True
        if swapped == False:
            break
    return A

def main():
    array = list(map(int,input("Enter the arry elements you wanna sort").split( )))
    n = len(array)
    sorted_output = bubble_sort(array , n)
    print(f"your array before sorting is {array} and after sorting is {sorted_output} ")

main()