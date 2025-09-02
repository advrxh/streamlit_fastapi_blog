from fastapi import FastAPI, HTTPException
from sqlmodel import Field, Session, SQLModel, create_engine, select
from typing import List

app = FastAPI()

class Blog(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    content: str

engine = create_engine("sqlite:///blog.db")
SQLModel.metadata.create_all(engine)

@app.post("/blogs", response_model=Blog)
def create_blog(blog: Blog):
    with Session(engine) as session:
        session.add(blog)
        session.commit()
        session.refresh(blog)
        return blog

@app.get("/blogs", response_model=List[Blog])
def get_blogs():
    with Session(engine) as session:
        return session.exec(select(Blog)).all()

@app.get("/blogs/{id}", response_model=Blog)
def get_blog(id: int):
    with Session(engine) as session:
        blog = session.get(Blog, id)
        if not blog:
            raise HTTPException(404, "Blog not found")
        return blog

@app.put("/blogs/{id}", response_model=Blog)
def update_blog(id: int, data: Blog):
    with Session(engine) as session:
        blog = session.get(Blog, id)
        if not blog:
            raise HTTPException(404, "Blog not found")
        blog.title, blog.content = data.title, data.content
        session.commit()
        session.refresh(blog)
        return blog

@app.delete("/blogs/{id}")
def delete_blog(id: int):
    with Session(engine) as session:
        blog = session.get(Blog, id)
        if not blog:
            raise HTTPException(404, "Blog not found")
        session.delete(blog)
        session.commit()
        return {"message": "Blog deleted"}
