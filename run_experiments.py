import time
import matplotlib.pyplot as plt

# Import the modularized functions
from algorithms.utils import create_random_matrix
from algorithms.baseline_multiply import deterministic_multiply
from algorithms.freivalds_test import freivalds_test, k_freivalds_test

# Set a default style for graphs
plt.style.use('ggplot')

def run_experiment_1():
    """
    Runs Experiment 1: Performance (Time vs. Matrix Size n)
    """
    print("Running Experiment 1: Performance Benchmark...")
    
    n_sizes = [10, 25, 50, 75, 100, 125, 150]
    times_n3 = [] # O(n^3) deterministic multiply
    times_n2 = [] # O(n^2) Freivald's test
    
    for n in n_sizes:
        print(f"  Testing n = {n}...")
        A = create_random_matrix(n)
        B = create_random_matrix(n)
        
        # 2. Time O(n^3) algorithm
        start_time = time.perf_counter()
        C = deterministic_multiply(A, B)
        end_time = time.perf_counter()
        times_n3.append(end_time - start_time)
        
        # 3. Time O(n^2) algorithm
        start_time = time.perf_counter()
        freivalds_test(A, B, C)
        end_time = time.perf_counter()
        times_n2.append(end_time - start_time)
        
    print("Experiment 1 Complete.\n")
    
    # Plotting the results
    plt.figure(figsize=(10, 6))
    plt.plot(n_sizes, times_n3, 'o-', label='O(n^3) Deterministic Multiply')
    plt.plot(n_sizes, times_n2, 's-', label="O(n^2) Freivald's Test")
    plt.xlabel("Matrix Size (n)")
    plt.ylabel("Time (seconds)")
    plt.title("Performance: Deterministic O(n^3) vs. Randomized O(n^2)")
    plt.legend()
    plt.grid(True)
    
    # Save the plot and show it
    plt.savefig("performance_graph.png")
    print("Generated 'performance_graph.png'.")
    plt.show()


def run_experiment_2():
    """
    Runs Experiment 2: Error Detection Probability
    """
    print("Running Experiment 2: Error Probability...")

    N_TRIALS = 1000
    MATRIX_SIZE = 50

    A = create_random_matrix(MATRIX_SIZE)
    B = create_random_matrix(MATRIX_SIZE)
    C_correct = deterministic_multiply(A, B)

    # Create an INCORRECT C'
    C_incorrect = [row[:] for row in C_correct]
    C_incorrect[0][0] = C_incorrect[0][0] + 1

    detections = 0
    for _ in range(N_TRIALS):
        if not freivalds_test(A, B, C_incorrect):
            detections += 1
            
    detection_rate = (detections / N_TRIALS) * 100

    print("Experiment 2 Complete.")
    print("--- Results for Report Table (Section 4.2) ---")
    print(f"  Total Trials: {N_TRIALS}")
    print(f"  Errors Detected (returned False): {detections}")
    print(f"  Observed Detection Rate: {detection_rate:.1f}%")
    print("----------------------------------------------\n")


def run_bonus_experiment():
    """
    Runs Bonus Experiment: Improving Reliability with k Iterations
    """
    print("Running Bonus Experiment: k-Iterations Test...")

    K = 10
    K_TRIALS = 100
    MATRIX_SIZE = 50 # Re-using size from Exp 2
    
    # Create new matrices for this test
    A = create_random_matrix(MATRIX_SIZE)
    B = create_random_matrix(MATRIX_SIZE)
    C_correct = deterministic_multiply(A, B)
    C_incorrect = [row[:] for row in C_correct]
    C_incorrect[0][0] = C_incorrect[0][0] + 1

    false_positives = 0
    for _ in range(K_TRIALS):
        if k_freivalds_test(A, B, C_incorrect, K):
            false_positives += 1

    print("Bonus Experiment Complete.")
    print("--- Results for Report (Section 5.3) ---")
    print(f"  k = {K} (Error chance <= {1/2**K:.6f})")
    print(f"  Total Trials: {K_TRIALS}")
    print(f"  False Positives (failures): {false_positives}")
    print("------------------------------------------\n")

if __name__ == "__main__":
    run_experiment_1()
    run_experiment_2()
    run_bonus_experiment()