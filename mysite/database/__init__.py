import uvicorn
from fastapi import FastAPI


chat_app = FastAPI()

if __name__ == '__main__':
    uvicorn.run(chat_app, host='127.0.0.1', port=8000)