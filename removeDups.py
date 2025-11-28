def removeDublicates(list):
    seen = set()
    newList = []
    for i in list:
        if i not in seen:
            seen.add(i)
            newList.append(i)
    return newList

if __name__ == "__main__":
    print(removeDublicates([1,2,3,2,3,5,3,6,3,6,3,]))