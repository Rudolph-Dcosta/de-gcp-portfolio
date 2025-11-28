def reverseAList(list):
    i = len(list) - 1
    newList = []
    while i >= 0:
        newList.append(list[i])
        i -= 1
    return newList

if __name__ == "__main__":
    
    list = [1,2,3,4,5]
    newList = reverseAList(list)
    print(f"{list} in reverse is {newList}")
