import time
import random
import sys
from sorts import insertion_sort, merge_sort, quick_sort, heap_sort

# We increase this to 20,000 because Quick Sort on 10,000 sorted elements 
# creates a very deep "stack" of function calls.
sys.setrecursionlimit(20000)

def stability_test():
    P = [(2, "A"), (1, "X"), (2, "B"), (2, "C"), (1, "Y")]
    print("Testing Stability on list P:")
    print("Insertion Sort:", insertion_sort(P))
    print("Quick Sort:", quick_sort(P))
    print("-" * 20)

def main():
    stability_test()
    
    sizes = [1000, 5000, 10000]
    algorithms = [
        ("Insertion", insertion_sort),
        ("Merge", merge_sort),
        ("Quick", quick_sort),
        ("Heap", heap_sort)
    ]
    
    print("Algorithm    Type       n=1000     n=5000     n=10000")
    print("---------------------------------------------------------")
    
    for name, sort_func in algorithms:
        # We process 'Random' first, then 'Sorted', then 'Reverse'
        for data_type in ["Random", "Sorted", "Reverse"]:
            times = []
            for n in sizes:
                # Generate the test data
                if data_type == "Random":
                    data = []
                    for k in range(n):
                        data.append(random.randint(0, n))
                elif data_type == "Sorted":
                    data = list(range(n))
                else: # Reverse
                    data = list(range(n, 0, -1))
                
                # Time the sorting process
                start_time = time.perf_counter()
                try:
                    sort_func(data)
                    end_time = time.perf_counter()
                    total_time = end_time - start_time
                    times.append(str(round(total_time, 4)) + "s")
                except RecursionError:
                    # If it still crashes on your specific computer, 
                    # this will catch it so the program keeps running.
                    times.append("CRASH")
            
            # Print the results in a clean row
            print(name.ljust(12), data_type.ljust(10), times[0].ljust(10), times[1].ljust(10), times[2].ljust(10))

if __name__ == "__main__":
    main()