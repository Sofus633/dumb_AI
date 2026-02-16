import numpy as np


class Matrix:
	def __init__(self, word_count):
		self.mat = np.zeros((word_count, word_count), dtype=np.int8)
		self.word_to_id = {}
		self.id_to_word = []

	def __str__(self):
		return str(self.mat)

	def add_connexion(self, word, word2):
		self.mat[self.word_to_id[word]][self.word_to_id[word2]] += 1;

	def add_word(self, word):
		if word not in self.word_to_id:
			self.word_to_id[word] = len(self.id_to_word)
			self.id_to_word.append(word)
	
	def geuss_next(self, word):
		idd = self.word_to_id[word]
		maxi = -1
		for i in range(0, len(self.mat[idd])):
			if (self.mat[idd][i] > self.mat[idd][maxi]):
				maxi = i
		return self.id_to_word[maxi]
			 


f = open("demofile.txt", "r")
words = f.read().split()


mat1 = Matrix(len(words));
print(words)
for i in range(0, len(words)):
	if (i + 2 < len(words)):
		mat1.add_word(words[i + 1])
		mat1.add_word(words[i])
		mat1.add_connexion(words[i], words[i + 1])

print(mat1)

prompt= input("")
word = mat1.geuss_next(prompt)
print(prompt, end=" ")
for i in range(0, 100):
	word = mat1.geuss_next(word)
	print(word, end=" ")