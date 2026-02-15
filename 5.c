#include<stdio.h>
#include<stdlib.h>
#include<time.h>

#define arraySize 5
#define randRange 10

void printArray(int *A, int n) { // Prints array in "n n n ... n" formatting
	for(int i = 0; i < n; i++)
		printf("%d ", A[i]);
	printf("\n");
}

void revInsertionSort(int *A, int n) { // Insertion sorts array A with n elements from largest to smallest
	for(int i = 1; i < n; i++) {
		int key = A[i];
		int j = i - 1;
		
		while(j >= 0 && A[j] < key) {
			A[j + 1] = A[j];
			j--;
		}
		A[j + 1] = key;
	}
}

int *randArray(int n, int r) { // Outputs a pointer to an array A with size n with numbres ranging from 0-r
	int *A = malloc(n * sizeof(int));
	for(int i = 0; i < n; i++)
		A[i] = rand() % r + 1;
	return A;
}

int main() {
	srand(time(NULL));
	
	int *A = randArray(arraySize, randRange);
	printf("A = ");
	printArray(A, arraySize);	

	revInsertionSort(A, arraySize);
	printf("Sorted A = ");
	printArray(A, arraySize);

	
	free(A);
	return 0;
}
