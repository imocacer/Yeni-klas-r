import numpy as np

# dizi=["22",22,555,"gg"]

# dizi1=np.array(["22",22,555,"gg"])

# print(dizi1)
# print(type(dizi1))



# # matris= np.array([[1,2],[3,4]])
# matris= np.array([[[1,2,3],[4,5,6],[7,8,9],[5,6,3,]]])

# print(matris)



# print(np.zeros(4))
# print(np.ones(8))
# print(np.arange(0,8,3))


# a = np.array([1,2,3,4,5,6])
# b = np.array([7,8,9,10,11,12])

# print(a+b)
# print(a*b)
# print(a**2)
# print(a[2]*b[5])



# x = np.array([[1,2,3], [4,5,6]])

# evlistesi = np.array([["Kadiköy","Maltepe","Ataşehir"], [5000,3000,6000] ])
# # print(evlistesi.T) #transpoz(tersine aldık)

# print("Toplam1:",np.sum(x))
# print("Ortalamas1:",np.mean(x))
# print("Maksimum:",np.max(x))
# print("Minimum:",np.min(x))

# # print(x.shape)
# # print(x.ndim)
# # print(x.size)
# # print(x.dtype)



# rastgele = np.random.randint(0,100,1)
# # range ile randint i karıştırma 
# print("Say1:", rastgele)

# def gamestart(rastgele):
# 	number = int(input("Lütfen sayı giriniz:"))
# 	if number == rastgele:
# 		print("Tebrikler Doğru cevap:", number)
# 	elif number < rastgele:
# 		print("Soğukkkk")
# 	elif abs(number - rastgele) <= 5:
# 		print("Sıcak")
# 	elif abs(number - rastgele) <= 3:
# 			print("Cok sıcak!")

# while True:
# 	gamestart(rastgele)




grup1 = np.random.randint(50,100,20)
grup2 = np.random.randint(50,100,20)

for i in range(20):
	if grup1[i] >= grup2[i]:
		print(grup1[i] ,"|" ,grup2[i] , "1.Gruptaki Öğrenci 2.Gruptaki Öğrenciden ", (grup1[i]-grup2[i]) , "fazla not aldı" )
		# print(grup2[i] ,"|" ,grup1[i] , "2.Gruptaki Öğrenci 1.Gruptaki Öğrenciden ", abs(grup2[i]-grup1[i]) , "fazla not aldı" )
		# print("---------------------------------------------------\n")
	elif grup1[i] <= grup2[i]:
		print(grup2[i] ,"|" ,grup1[i] , "2.Gruptaki Öğrenci 1.Gruptaki Öğrenciden ", abs(grup2[i]-grup1[i]) , "fazla not aldı" )

		

    

# grup1 = np.random.randint(50,100,20)
# grup2 = np.random.randint(50,100,20) 

# for i in range(20):
# 	if grup1[i] >= grup2[i] and grup1[i] <= grup2[i]:
# 		print(grup1[i] ,"|" ,grup2[i] , "1.Gruptaki Öğrenci 2.Gruptaki Öğrenciden ", (grup1[i]-grup2[i]) , "fazla not aldı")
# 		print(grup2[i] ,"|" ,grup1[i] , "2.Gruptaki Öğrenci 1.Gruptaki Öğrenciden ", (grup2[i]-grup1[i]) , "fazla not aldı" )

# # kontrol=grup1[i] >= grup2[i] and grup1[i] <= grup2[i]
























