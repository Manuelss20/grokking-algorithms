def main():
    
    array =[156, 141, 35, 94, 88, 61, 111]
    print(selection_sort(array))


def find_greatest(arr):
    greatest = arr[0]
    greatest_index = 0

    for i in range(1, len(arr)):
        if arr[i] > greatest:
            greatest = arr[i]
            greatest_index = i

    return greatest_index


def selection_sort(arr):
    newArray = []

    for _ in range(len(arr)):
        greatest = find_greatest(arr)
        newArray.append(arr.pop(greatest))

    return newArray


if __name__ == '__main__':
    main()
    