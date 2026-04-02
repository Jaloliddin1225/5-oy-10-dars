import  time
from  multiprocessing import  Process


# --------------1
def numbers(son:int):
    birlar = son%10
    onlar = son//10%10
    yuzlar = son//100
    print(onlar + yuzlar + birlar)


# -----------------------2
def matn():
    names = ['alfred','tabitha','william','arla']
    natija = []
    for i in names:
        natija.append(i.title())

    print(natija)


# ---------------------------------3


def royxat():
    scores = [66,90,68,59,76,60,88,74,82,65]
    natija = []

    for i in scores:
        if i>75:
            natija.append(i)
    print(natija)





# -------------------------------------------4


def palindrom():
    words = ['kitob','oftob','Anna','Jasur','arra','tesha',"Og'abek",'Jaloliddin','Alla','Kazak']
    natija = []

    for i in words:
        if i[0].lower() == i[-1].lower():
            natija.append(i)
    print(natija)


# --------------------------------------------------5

def matnn(text:str):

    yangi = ''
    i = 0

    while i<len(text):
        if text[i]=='e':
            yangi+='3'
        else:
            yangi+=text[i]
        i+=1
    print(yangi)

# ---------------------------------------------------6

def text(matn:str):

    yangi = ''
    i = 0

    while i<len(matn):
        if matn[i]==' ':
            yangi+=''
        else:
            yangi+=matn[i]
        i+=1
    print(yangi)



if __name__ == '__main__':


    start = time.time()

    time.sleep(0.5)

    pr1 = Process(target=numbers(123))
    pr2 = Process(target=matn)
    pr3 = Process(target=royxat)
    pr4 = Process(target=palindrom)
    pr5 = Process(target=matnn('saleem'))
    pr6 = Process(target=text('salo           m'))


    pr1.start()
    pr2.start()
    pr3.start()
    pr4.start()
    pr5.start()
    pr6.start()

    pr1.join()
    pr2.join()
    pr3.join()
    pr4.join()
    pr5.join()
    pr6.join()


    stop = time.time()


    print(f"Dastur  {round(stop - start,2)} sekunda ishladi")



#Rekursiyaga oid masalalar


def summa(n):
    if n == 1:
        return  1
    return  n + summa( n - 1)


print(summa(10))


def faktorial(n):
    if n == 1:
        return 1

    return n * faktorial(n - 1)

print(faktorial(5))


def yigindi(n):
    if n == 0:
        return 0

    return n % 10 + yigindi(n // 10)


print(yigindi(123))


def print_numbers(n):
    if n == 0:
        return

    print_numbers(n - 1)
    print(n)

print_numbers(10)




def print_numbers2(n):
    if n == 0:
        return

    print(n)
    print_numbers2(n - 1)


print_numbers2(10)




