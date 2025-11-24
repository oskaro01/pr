import argparse

def ins():
    arr= [4, 9, 3, 5, 1, 6]

    for i in range(1, len(arr)): 
        k = arr[i]
        j = i-1

        while j >= 0 and k < arr[j]:
            arr[j+1] = arr[j]
            j = j-1 # will stop when j is -1 # keep decreasing 

        arr[j+1] = k

    print("sorted with insertsort >> ", arr)


def bin():
    arr= [1, 3, 4, 5, 6, 9]
    target = 5

    low = 0 # index
    high = len(arr) - 1 # index
     

    while low <= high:

        mid = (low + high) // 2 # index
        if arr[mid] == target: # compaing ele ,not index
            print(f"target{target} found at index{mid}")
            return
        elif arr[mid] < target:
            low = mid + 1
        elif arr[mid] > target:
            high = mid - 1

def mer():
    arr1 = [1, 3, 5, 7, 9]
    arr2 = [0, 2, 4, 6, 8]

    arr1.extend(arr2)  # This approach appends elements of the 
    # second list into the first, saving a tiny bit of memory 
    # by not creating a brand‑new list.

    print("the merged arr >> ",arr1)

def tpmer():
    arr1 = [1, 3, 5, 7, 9]
    arr2 = [0, 2, 4, 6, 8]

    i, j = 0, 0
    merged = []

    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            merged.append(arr1[i])
            i += 1
        else:
            merged.append(arr2[j])
            j += 1

    # Add whatever remains
    merged.extend(arr1[i:])
    merged.extend(arr2[j:])

    print("merged sorted list >>", merged)

# arr1[i:] means "slice from index i to the end".
# If nothing is left, it just adds an empty list (safe).
# .extend() adds each element from that slice into the list.
# arr1[i:]  # means: "take everything from index i to the end of arr1"
# arr2[j:]  # same for arr2






if __name__ == "__main__": # This block ensures that this script runs only when executed directly, not when imported 
    parser = argparse.ArgumentParser() # Create a parser object to handle command-line arguments
    parser.add_argument("command", choices=["ins", "bin", "mer", "tpmer"])     # Add a required positional argument named "command"  # choices=["tpa"] means the only accepted value is "tpa"  # If someone runs this script without "tpa", it will throw an error
    args = parser.parse_args() # Parse the arguments entered in the command line
    if args.command == "ins":     # Check if the command entered was "slw"
        ins()
    elif args.command == "bin":     # Check if the command entered was "slw"
        bin()
    elif args.command == "mer":
        mer()
    elif args.command == "tpmer":
        tpmer()