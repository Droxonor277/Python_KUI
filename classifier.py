
import argparse
from cgi import print_arguments
from symtable import Symbol
import numpy as np
from PIL import Image
import os
import math

# Zpracování argumentů na příkazové řádce
def setup_arg_parser():
    parser = argparse.ArgumentParser(description='Learn and classify image data.')
    parser.add_argument('train_path', type=str, help='path to the training data directory')
    parser.add_argument('test_path', type=str, help='path to the testing data directory')
    mutex_group = parser.add_mutually_exclusive_group(required=True)
    mutex_group.add_argument('-k', type=int, 
                             help='run k-NN classifier (if k is 0 the code may decide about proper K by itself')
    mutex_group.add_argument("-b", 
                             help="run Naive Bayes classifier", action="store_true")
    parser.add_argument("-o", metavar='filepath', 
                        default='classification.dsv',
                        help="path (including the filename) of the output .dsv file with the results")
    return parser

# Načtení PNG obrázku do pole s hodnotami šedi
def TLDR(impath):

    image_vector = np.array(Image.open(impath)).astype(int).flatten()
    return image_vector

# Načte cestu a vytvoří z png obrázku na dané adrese vector
# Jeho vstupy jsou obrázek a složka, ze které ho má vzít
def make_vector(file,picture):

    path = ""

    path += file + "/" + picture
    vector = TLDR(path)

    return vector

# Přečtení trénovacích dat ze složky a jejich uložení do slovníku
def Read_train_and_dsv(file):

    truth_file = "truth.dsv"
    path = ""
    Read_dsv = dict()


    path += file + "/"  + truth_file
    f = open(path, "r")

    for line in f:
        k = line.strip()
        l = k.split(':')
        Read_dsv[l[0]] = l[1] 

    f.close()
    
    return Read_dsv

# Přečtení testovacích dat ze složky a jejich uložení do slovníku
def Read_test_data_kNN(file):
    
    Read_dict = dict()
    
    for fname in os.listdir(file):
        Read_dict[fname] = ''

    return Read_dict

# Přečtení testovacích dat ze složky a jejich uložení do slovníku
def Read_test_data_bayers(file):
    Read_dict = list()
    
    for fname in os.listdir(file):
        Read_dict.append(fname)

    return Read_dict

# Vypočítání počtu trénovacích obrázků,vytvoření listu vektorů s hodnotami šedi z jednotlivých 
# pixelů z trénovací sady obrázků a vytvoření listu názvů vektorů které odpovídá pořadí vektorů.
def make_vektor_list_kNN(dsv_file,train_path):

    Train_data_vectors = list()#list() # list pro vektory trénovaných obrázků
    Train_data_vectors_names = list() # list pro jména znaků testované vektory
    count = 0 # počet trénovacích obrázků

    for train_pic in dsv_file:  
        count += 1
        
        Train_data_vectors = np.append( Train_data_vectors,make_vector(train_path,train_pic)) 
        Train_data_vectors_names = np.append(Train_data_vectors_names,dsv_file[train_pic])

    return Train_data_vectors,Train_data_vectors_names,count

# Vypočtení euklidovské vzdálenosti mezi dvěmi obrázky 
def Accuraciton(test_file,test_pic,im1):

    # cesta
    path_pic2 = ""
    path_pic2 += test_file + "/" + test_pic

    # vypočtání hodnot šedi u testovaného a udělán rozdíl mezi testovanou a
    # trénovací tabulkou
    im2 = np.array(Image.open(path_pic2)).astype(int).flatten()
    diff = im1 - im2
    d1 = np.sqrt(np.sum(np.square(diff)))
    
    return d1

# Vypočtení euklidovské vzdálenosti mezi dvěmi obrázky 
def Accuraciton_train(train_file,train_pic):

    #cesta
    path_pic1 = "" 
    path_pic1 += train_file + "/" + train_pic

    # vypočítání hodnot šedi 
    im1 = np.array(Image.open(path_pic1)).astype(int).flatten()

    return im1

# k-NN klasifikátor
def K_NN_classifier( train_path ,test_path,Test_data,dsv_file,k):

    Position_vectors = dict() # pomocná proměná 
    __,Train_data_vectors_names,__ = make_vektor_list_kNN(dsv_file,train_path)

    # předpočítání a uložení všech tabulek s hodnotami šedi do slovníku
    for i in dsv_file:
        Position_vectors[i] = Accuraciton_train(train_path,i)
    
    for test_pic in Test_data:
  
        # pomocný slovním pro uložní rozdílu tabulek šedi testovaných a
        # vytrénovaných
        Distance_vectors = dict()  

        # uspořádaný list pro uložení seřazené veliskoti vektorů
        Distance_sort_vectors = list()
        index = 0 # pomocná proměná pro uložení indexu

        # proměná pro uložení nazvu vektorů s nejmenší vzdáleností od 
        # testovaného
        Names_class_vector = list() 
        number_of_characters = 0 # počet znaků 

        # pomocná proměná pro uložení názvu nejpravděpodobnějšího vektoru
        temp_values = list() 

        # uložení do pole vypočtené vzdálenosti vektorů
        for train_pic in Position_vectors:
            Distance_vectors[train_pic] = Accuraciton(test_path,test_pic,Position_vectors[train_pic])
        
        # seřazení podle vzdálenosti od nejmenšího do největšího a přemění
        # slovíku na pole 
        Distance_sort_vectors = np.sort(np.array(list(Distance_vectors.values())))
        
        # předání hodnot ze slovníku na pozdější zpracování
        Distance_vectors = np.array(list(Distance_vectors.values()))

        # vyhledání k-nejbližších sousedů a uložení jejich jmen
        for i in Distance_sort_vectors[:k]:
            index = np.where(Distance_vectors == i)
            Names_class_vector = np.append(Names_class_vector, Train_data_vectors_names[int(index[0][0])])

        # vypočítání počtu stejných znaků
        temp_values,number_of_characters = np.unique(Names_class_vector,return_counts=True) 

        # rozhodnotí a uložení znaku s nejvyšší četností do slovníku 
        Test_data[test_pic] = temp_values[np.where(number_of_characters == max(number_of_characters))][0]

    return  Test_data

def make_train_pst_list_for_bayes(count,Train_data_vectors,Train_data_vectors_names,size_picture):
    interval_list = dict() # slovník pro natrénované intervaly
    symbol = '' # čtený symbol
    
    # Vytvoření vektorů o velikosti počtu pixelů v obrázcích ve formátu 1D vektoru 
    interval1 = [5]*size_picture
    interval2 = [5]*size_picture
    interval3 = [5]*size_picture 
    interval4 = [5]*size_picture
    interval5 = [5]*size_picture 
    interval6 = [5]*size_picture 
    
    temp = 0 # temp pro pohyb v listu se jmény vekturů v trénovací sadě
    count_sym = 1 # počet znaků ve třídě
    count_add_elements = 0 # počet všech přidaných elementů

    for k in Train_data_vectors:

        # if pro zapamatování prvního znaku 
        if symbol == '':
            symbol = Train_data_vectors_names[temp]

        # pokud-li se změní  symbol, tak se hodnoty z předešlého uloží do slovnku,resetují se hodnoty
        # , přepíše se starý symbol a provedení vyhlazování    
        elif symbol != Train_data_vectors_names[temp]:

            interval_list[symbol] = [np.array(interval1)/(count+count_add_elements),np.array(interval2)/(count+count_add_elements),
                                    np.array(interval3)/(count+count_add_elements),np.array(interval4)/(count+count_add_elements),
                                    np.array(interval5)/(count+count_add_elements),np.array(interval6)/(count+count_add_elements)] 
            symbol = Train_data_vectors_names[temp]
            
            interval1 = interval2 = interval3 = interval4 = interval5 = interval6 = []
            interval1 = [5]*size_picture
            interval2 = [5]*size_picture
            interval3 = [5]*size_picture 
            interval4 = [5]*size_picture 
            interval5 = [5]*size_picture 
            interval6 = [5]*size_picture 
            count_sym = 1
            count_add_elements = 0

        elif symbol == Train_data_vectors_names[temp]:
            count_sym += 1
            
        # přičtení +1 do intevalu ve kterém se nachází daná hodnota šedi
        temp_temp = 0
        for i in range(size_picture):

            if 0 <= k[i] and k[i] <= 60:
                interval1[temp_temp] += 1
                count_add_elements += 1
            elif 61 <= k[i] and k[i] <= 100:
                interval2[temp_temp] += 1
                count_add_elements += 1
            elif 101 <= k[i] and k[i] <= 130:
                interval3[temp_temp] += 1
                count_add_elements += 1
            elif 131 <= k[i] and k[i] <= 160:
                interval4[temp_temp] += 1
                count_add_elements += 1
            elif 161 <= k[i] and k[i] <= 200:
                interval5[temp_temp] += 1
                count_add_elements += 1
            elif 201 <= k[i] and k[i] <= 255:
                interval6[temp_temp] += 1
                count_add_elements += 1
                
            temp_temp += 1
        temp += 1

        # zapsání poslední hodnoty do slovníku a provedení lapsaova vyhlazování
        interval_list[symbol] = [np.array(interval1)/(count+count_add_elements),np.array(interval2)/(count+count_add_elements),
                                np.array(interval3)/(count+count_add_elements),np.array(interval4)/(count+count_add_elements),
                                np.array(interval5)/(count+count_add_elements),np.array(interval6)/(count+count_add_elements)] 

    return interval_list

# Vypočítátí pst pro danou hodnotu šedi z testovacího obrázku pro každý znak
def Compute_pst_list(interval_list,pst,vektor,temp,count,count_each_classes):
    for k in interval_list:

        # Nalezení pst z jednotlivých intervalů hodnot šedi v jednotlivých pixelech a apriorní pst
        if 0 <= vektor[temp] and vektor[temp] <= 60:

            pst[k] += math.log(interval_list[k][0][temp]) + math.log(count_each_classes[k]/count)
        elif 61 <= vektor[temp] and vektor[temp] <= 100: 

            pst[k] += math.log(interval_list[k][1][temp]) + math.log(count_each_classes[k]/count)
        elif 101 <= vektor[temp] and vektor[temp] <= 130:

            pst[k] += math.log(interval_list[k][2][temp]) + math.log(count_each_classes[k]/count)
        elif 131 <= vektor[temp] and vektor[temp] <= 160:
            
            pst[k] += math.log(interval_list[k][3][temp]) + math.log(count_each_classes[k]/count)
        elif 161 <= vektor[temp] and vektor[temp] <= 200:
            
            pst[k] += math.log(interval_list[k][4][temp]) + math.log(count_each_classes[k]/count)       
        elif 201 <= vektor[temp] and vektor[temp] <= 255:
            
            pst[k] += math.log(interval_list[k][5][temp]) + math.log(count_each_classes[k]/count)
        else: 
            print("Wrong!")

    return pst

# Vybrání nejlepší pst a příslušného znaku
def Choose_best_pst(pst,temp_maxpst,sym_max):
    for i in pst:
        
        # vybrání znaku s nejvyší pst
        if temp_maxpst == 0: # první znak 
            temp_maxpst = pst[i]
            sym_max = i                
        elif pst[i] > temp_maxpst:
            temp_maxpst = pst[i]
            sym_max = i    

    return sym_max,temp_maxpst

# Založení slovníku s nulovými hodnotami pro další hledání pst
def Reset_pst_dict(interval_list,pst):
    for k in interval_list:
        pst[k] = 0

    return pst 

# Vypočítání počtu trénovacích obrázků,vytvoření listu vektorů s hodnotami šedi z jednotlivých 
# pixelů z trénovací sady obrázků a vytvoření listu názvů vektorů které odpovídá pořadí vektorů.
def make_vektor_list_bayers(dsv_file,train_path):

    Train_data_vectors = list() # list pro vektory trénovaných obrázků
    Train_data_vectors_names = list() # list pro jména znaků testované vektory
    count = 0 # počet trénovacích obrázků
    temp = 0
    symbol =  ''
    count_each_classes = dict()

    for train_pic in dsv_file:  
        count += 1
        Train_data_vectors.append(make_vector(train_path,train_pic))
        Train_data_vectors_names.append(dsv_file[train_pic])
        #print(symbol)
        if symbol == '':
            symbol = dsv_file[train_pic]
            temp = 1
        elif symbol != dsv_file[train_pic]:
            #print(temp)
            count_each_classes[symbol] = temp
            temp = 1
            symbol = dsv_file[train_pic]
        elif symbol == dsv_file[train_pic]:
            temp += 1 
        #print(temp)
    count_each_classes[symbol] = temp
    #print(count_each_classes)
    return Train_data_vectors,Train_data_vectors_names,count,count_each_classes 

# Naivní bayersův klasifikátor
def Bayers_classifier(train_path,test_path,dsv_file,Test_data):
    Train_data_vectors = list() # list pro vektory trénovaných obrázků
    Train_data_vectors_names = list() # list pro jména znaků testované vektory
    Test_data_vectors = list() # list pro vektory testovaných obrázků
    count = 0 # počet trénovacích obrázků
    interval_list = dict() # slovník pro natrénované intervaly
    size_picture = 0 # počet pixelů v obrázku
    pst = dict() # pst slovník 
    symbols = list()
    Found_values = dict() 

    Train_data_vectors,Train_data_vectors_names,count,count_each_classes = make_vektor_list_bayers(dsv_file,train_path)   

    #print(count)
    # vytvoření listu vektorů s hodnotami šedi z jednotlivých pixelů z testovací sady obrázků
    for test_pic in Test_data:
        Test_data_vectors.append(make_vector(test_path,test_pic))

    # Nalezení velikosti obrázků
    itemindex = np.where(Train_data_vectors[0]==Train_data_vectors[0][-1])
    size_picture = itemindex[0][0] +1
    
    interval_list = make_train_pst_list_for_bayes(count,Train_data_vectors,Train_data_vectors_names,size_picture)
    
    # resetuje dict
    pst = Reset_pst_dict(interval_list,pst)


    for vektor in Test_data_vectors:

        for temp in range(size_picture):

            pst = Compute_pst_list(interval_list,pst,vektor,temp,count,count_each_classes)

        temp_maxpst = 0 # konstatnta pro nalezení nejměnšího čísla == největší pst, že to bude daný znak 
        sym_max = '' # proměná pro uložení nalezeného znaku s nejvyší pst

        sym_max,temp_maxpst = Choose_best_pst(pst,temp_maxpst,sym_max)   
        
        # přidání nejlepšího symbolu do listu
        symbols.append(sym_max)  

        # resetuje dict
        pst = Reset_pst_dict(interval_list,pst)
    
    # zapíše výsledek do sloníku pro další zpracování
    temp = 0
    for test_pic in Test_data:
        Found_values[test_pic] = symbols[temp]
        temp += 1
    
    return Found_values

# uloží soubor do složky v dsv formátu do osuboru budou 
# zapsány jako název obrázku + ":" + Písmeno které by to mělo být
# vrácí none
def save_dsv_file(file,Found_values):
    f = None
    f = open(file, 'w')
    f = open(file, 'a')
    for picture in Found_values:
        f.write(picture + ":" + Found_values[picture] + "\n")
    f.close()   

    return None

def main():
    parser = setup_arg_parser()
    args = parser.parse_args()

    dsv_file = dict()
    Test_data_kNN = dict()
    Test_data_bayers = list()
    
    dsv_file  = Read_train_and_dsv(args.train_path)

    Found_values = dict()

    if args.k is not None:
        Test_data_kNN = Read_test_data_kNN(args.test_path)
        Found_values = K_NN_classifier(args.train_path,args.test_path,Test_data_kNN,dsv_file,args.k)
    
    elif args.b:
        Test_data_bayers = Read_test_data_bayers(args.test_path)
        Found_values = Bayers_classifier(args.train_path,args.test_path,dsv_file,Test_data_bayers)

    # jak se vytvoří ta složka dvs pomocí [-o (cesta)]?
    if args.o:
        save_dsv_file(args.o,Found_values)

if __name__ == "__main__":
    main()
