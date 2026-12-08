# Multithreading = Multiple workers, each with their own thread.
# Asyncio = One worker managing multiple tasks by switching whenever a task has to wait.

# concurrency & asynchronous programming
# concurrency:- making progress on several tasks in overlapping period "dealing with many things at once"

# asynchronous programming:- current excecution does not wait for an operation to finish.
#                            makes progress with other work while a opertions waits


# asyncio :- python library to write async code (single thread)

# blocking vs non-blocking:- 
# blocking:- makes the program wait until it is finished
# non - blocking: lets the program continue while the work is pending

# CPU Bound Work VS I/O Bound Work 
# CPU Bound Work:- work that keeps CPU busy computing (usually needs parellism / multiprocessing)
# I/O Bound Work:- Interaction B/W CPU and something outside of CPU(network, disk, database, user)
#                  spends lot of time waiting for external system to responds
#                  usually needs concurrency

# normal function :- Start -> End
# coroutines:- function that can pause/suspend & then resume
#              Start -> Pause -> Resume -> Pause -> Resume -> Finish
#                       (await)            
# (await)
#              Pause at pre-defined points[cooperative multi-tasking]
#              Benefit of coroutine:- [explict control flow, cooperative, prevent blocking]

# tasks:-

# future:-

# event loop:-





#/////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# normal sequential function
# Synchronus Program
# why this is synchronous? :- Because one we are waiting for one task to finish before starting other
# suppose we are downloading 100 image it takes 100*3=300 seconds because each image is approx taking 3 seconds.

# import time

# def call_api(url):
#     print(f"calling api for image")
#     time.sleep(3)
#     print(f"received api response for --{url} !!!")

# def download_image(name):
#     print("starting download")
#     call_api(f"images.com/download/{name}")
#     print(f"done downloadig --{name}")

# start = time.time()

# download_image("image-1.jpg")
# download_image("image-2.jpg")

# time_taken = time.time() - start

# print(f"Total time taken {time_taken:.2f}")