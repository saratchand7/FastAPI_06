#Synchronous Execution and Asynchrnous
#Sync --> function waits for an operation to finish
#Aync --> can suspend while waiting for an awaitable operation
'''import time
def task(name):
    To illusrate basics execution
    time.sleep(2)
    print(name,"Completed")
task("Order for Yash: ")
task("Order for Sandy: ")
task("Order for Manoj: ")

#Concureent mechanism
import asyncio
async def task(name):
    await asyncio.sleep(2)
    print(name,'Completed')
async def main():
    await asyncio.gather(task("Order : A"),
                         task("Order : B"),
                         task("Order : manoj")),
asyncio.run(main())'''

#Use async def with non-blocking,awaiting librarries.. - > FASTAPI
#FASTAPI runs ordinary route funcions,in a thread pool..
#Pydantic --> Python data validation and serialization library

from fastapi import FastAPI
import uvicorn
#create an object
app = FastAPI(title="Welcome")
@app.get('/')
def home():
    return {'message': 'Welcome to the journey of FASTAPI',
            'batch':'PFS-VSP-006',
            'name':['sarat','lahar']}
    #return 'message': 'Welcome to the journey of FASTAPI'

if __name__ == '__main__':
    uvicorn.run(app,port=8002)