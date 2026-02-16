import numpy as np
import random

class Matrix:
	def __init__(self):

		self.word_to_id = {}
		self.id_to_word = []


	def __str__(self):
		return str(self.mat)

	def init_matrix(self):
		size = len(self.word_to_id)
		self.mat = np.zeros((size, size), dtype=np.int32)

	def add_connexion(self, word, word2):
		self.mat[self.word_to_id[word]][self.word_to_id[word2]] += 1;

	def remove_connexion(self, word, word2):
		self.mat[self.word_to_id[word]][self.word_to_id[word2]] += 1;

	def add_word(self, word):
		if word not in self.word_to_id:
			self.word_to_id[word] = len(self.id_to_word)
			self.id_to_word.append(word)
	
	def geuss_next(self, word):
		if word not in self.word_to_id:
			return random.choice(self.id_to_word)
		i = self.word_to_id[word]
		row = self.mat[i]
		if np.sum(row) == 0:
			return random.choice(self.id_to_word)

		probabilities = row / np.sum(row)
		next_id = np.random.choice(len(row), p=probabilities)
		return self.id_to_word[next_id]



f = open("demofile.txt", "r")
words = f.read().split()


mat1 = Matrix();

for word in words:
    mat1.add_word(word)

mat1.init_matrix()

for i in range(len(words) - 1):
    mat1.add_connexion(words[i], words[i + 1])

print(mat1)

prompt= input("Enter a word from the demofile.txt: ")
word = mat1.geuss_next(prompt)
print(prompt, end=" ")
for i in range(0, 100):
	word = mat1.geuss_next(word)
	print(word, end=" ")