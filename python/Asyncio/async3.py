import asyncio
import time

async def call_api(url):                                # couroutine
    # the moment i write async before any function, that function become coroutine. 
    print(f"calling api for image")
    time.sleep(3)
    print(f"received api response for --{url} !!!")

async def download_image(name):                         # coroutine
    print("starting download")
    await call_api(f"images.com/download/{name}")
    print(f"done downloadig --{name}")

# we will need some kind of manager or some kind of third party entity which will keep track of this download image 1 and image 2
# Scheduler/Eventloop
# Eventloop:- this is the main concept or heart of the asyncio. 
# this eventloop is doing all the work. 
# this eventloop is going to manage these things and execute them one by one.





download_image("image-1.jpg")            
download_image("image-2.jpg") 
# if I run this code, i cant do this download image. i cant call this function because we dont have have function anymore.
# what we have is a co-routine.
# in order to run co-routine i need another co-routine. 
# i am going to call it in the main function

async def main():   # i am going to call this is my main function and this is also a co-routine because this is also having a async here 
#                               i will put all my code in this main coroutine.
    start = time.time()


    download_image("image-1.jpg")      
    download_image("image-2.jpg")     
    # if you look at this download image now, this is a function call. if i run this code, it is not going to execute anything.


    await download_image("image-1.jpg")                  # coroutine object
    await download_image("image-2.jpg")                  # coroutine object




    coro3 = download_image("image-3.jpg")                  # coroutine object
    print(f"here {type(coro3)}")

    print(f"here {type(await coro3)}")

    print(type( download_image))



    time_taken = time.time() - start

    print(f"Total time taken {time_taken:.2f}")


# whenever we are running this main coroutine, it cannot just run on its own. 
# it has to run in the event loop. 
# there are different ways of interacting with the event loop.
# most simplest way is asyncio.run method
asyncio.run(main())
# this is how i am running the main coroutine
