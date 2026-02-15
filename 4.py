import random
import time
import math
import matplotlib.pyplot as plt
import numpy as np

def method1(A): 
	n = len(A)
	maxVal = A[0]
	for i in range(n):
		isMax = True
		for j in range(n):
			if A[j] > A[i]:
				isMax = False
				break
		if isMax:
			maxVal = A[i]
			return maxVal
	return maxVal

def method2(A):
	n = len(A)
	maxVal = A[0]
	for i in range(n):
		if A[i] > maxVal:
			maxVal = A[i]
	return maxVal

def avgTime(func, A, reps=5): # calculates the average time for the function to run
	total = 0.0
	for _ in range(reps):
		start = time.perf_counter()
		func(A)
		end = time.perf_counter()
		total += (end - start)
	return total / reps

def main():
	random.seed(42)

	nValues = [200, 400, 600, 800, 1000, 1200, 1400, 1600, 1800, 2000, 2200]
	
	t1_values = []
	t2_values = []

	for n in nValues:
		A = np.random.randint(0, 10**7, size=n)

		t1 = avgTime(method1, A, reps=3)
		t2 = avgTime(method2, A, reps=10)
		
		t1_values.append(t1)
		t2_values.append(t2)
		print(f"n={n:4d} | method1 = {t1:.6f}s | method2 = {t2:.6f}s")
	plt.figure(figsize=(9,5))
	plt.plot(nValues, t1_values, marker='o', label='Method 1')
	plt.plot(nValues, t2_values, marker='s', label='Method 2')
	plt.xlabel('n')
	plt.ylabel('Avg Time (s)')
	plt.title('Method 1 vs. Method 2')
	plt.grid(True)
	plt.legend()
	plt.tight_layout()
	plt.show()	

	nValues2  = list(range(1,21))
	
	factorial = [math.factorial(n) for n in nValues2]
	pow2 = [2**n for n in nValues2]
	
	plt.figure(figsize=(8,5))
	plt.semilogy(nValues2, factorial, marker='o', label='n!')
	plt.semilogy(nValues2, pow2, marker='s', label='2^n')

	plt.xlabel('n')
	plt.ylabel('Value')
	plt.title('n! vs. 2^n')
	plt.grid(True, which='both')
	plt.legend()
	plt.tight_layout()
	plt.show()

if __name__ == "__main__":
	main()
