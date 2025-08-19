from fastapi import FastAPI

from pydantic import BaseModel


app = FastAPI()


class MemeModel(BaseModel):
    name : str
    surname : str
    quote : str


database = {
    1 : {
        'name' : 'John',
        'surname' : 'Marston',
        'quote' : 'I AM JOHN MARSTON'
    },
    2 : {
        'name' : 'John',
        'surname' : 'Pork',
        'quote' : 'I am calling'
    }
}


@app.get('/get-id/{db_id}')
async def get_by_id(db_id : int):
    return database[db_id]


@app.get('/get-by-name')
async def get_by_name(name : str) -> dict:
    for id in database:
        if database[id]['name'] == name:
            return database[id]
    return {'Data' : 'NOT FOUND'}



@app.get('/get-combined/{db_id}')
async def get_combined(name : str, db_id : str) -> dict:
    for db_id in database:
        if database[db_id]['name'] == name:
            return database[db_id]
    return {'Data' : 'NOT FOUND'}


@app.post('/post/{db_id}')
async def post_meme(db_id : int, meme : MemeModel):
    if db_id in database.keys():
        return {'Error' : 'Code 400'}
    database[db_id] = meme
    return {'Success' : 'Code 200', 'Created' : database[db_id]}


@app.put('/update/{db_id}')
async def upd(db_id : int, meme : MemeModel):
    if db_id not in database:
        return {'ERROR' : 'Code 400'}
    
    database[db_id] = meme
    return database[db_id]


@app.delete('/delete/{db_id}')
async def delete_meme(db_id : int):
    if db_id not in database:
        return {'ERROR' : 'Code 400'}
    
    del database[db_id]
    return {'Success!' : 'Code 200'}