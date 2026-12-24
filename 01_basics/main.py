"""
Basic introduction to FastAPI.

Creates a FastAPI application with two GET endpoints:
- GET /: Returns a welcome message.
- GET /about: Returns a simple about message.
"""

from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def root():
    return {'messaeg': 'Hello World, this is the root'}

@app.get('/about')
def about():
    return {'messaeg': 'Simple about endpoint'}
