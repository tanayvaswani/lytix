from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "ok"}


@app.get("/{id}")
def get_item_id(id: str):
    return {"id": id}
