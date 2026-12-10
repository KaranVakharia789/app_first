from fastapi import APIRouter
from pydantic import BaseModel

curdApp = APIRouter()

todo = []

class TodoItem(BaseModel):
    id: int
    title: str
    completed: bool

@curdApp.post("/todos")
def create_todo(item: TodoItem):
    todo.append(item)
    return {
        "message": "Todo item created successfully!", 
        "item": todo
        }

@curdApp.get("/todos")
def get_todos():
    return 

# get single data by id ***********************************
@curdApp.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for item in todo:
        if item.id == todo_id:
            return item
    return {"message": "Todo item not found."}

# Update data by id ***********************************
@curdApp.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_item: TodoItem):
    for index, item in enumerate(todo):
        if item.id == todo_id:
            todo[index] = updated_item
            return {
                "message": "Todo item updated successfully!", 
                "item": updated_item
                }
    return {"message": "Todo item not found."}

# DELETE data by id ***********************************
@curdApp.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, item in enumerate(todo):
        if item.id == todo_id:
            deleted_item = todo.pop(index)
            return {
                "message": "Todo item deleted successfully!", 
                "item": deleted_item
                }
    return {"message": "Todo item not found."}