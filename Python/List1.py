def logic():

    list = [10,20,30,40]

    max = 0
    for i in range(len(list)): 
        if(list[i] > max):
            max = list[i]

    print(f"Max is : {max}")


def main():
    logic()
if __name__ == "__main__":
    main()