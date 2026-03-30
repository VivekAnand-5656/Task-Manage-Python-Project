
from src.tasks.dtos import TaskSchema,TaskComplete
from sqlalchemy.orm import Session    # Type of DB
from src.tasks.models import TaskManager
from fastapi import HTTPException 
from src.users.models import UserModel
# ------- Create Tasks --------
def create_task(body:TaskSchema, db:Session, user):
    data = body.model_dump()
    print(body.model_dump())
    new_task = TaskManager(
        title = data["title"],
        description = data["description"],
        is_completed = data["is_completed"],
        user_id = user["id"]

    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

# ------------- Get Tasks --------
def get_all_tasks(db:Session, user:UserModel):
    tasks = db.query(TaskManager).filter(TaskManager.user_id == user["id"]).all()
    return tasks

# ------ Get Task By Id -----
def get_one_task(task_id:int,db:Session, user:UserModel):
    one_task:TaskManager = db.query(TaskManager).get(task_id)
    if not one_task:
        raise HTTPException(404,detail="Task not found")
    if one_task.user_id != user["id"]:
        raise HTTPException(401, detail="You are not allowed to see this task !")
    return  one_task

# ----------- Update Task By Id ---------
def update_task_by_id(body:TaskSchema,task_id:int,db:Session, user:UserModel):
    one_task:TaskManager = db.query(TaskManager).get(task_id)
    if not one_task:
        raise HTTPException(404,detail="Task Not Found")
    
    if one_task.user_id != user["id"]:
        raise HTTPException(401, detail="You are not allowed to update this task ❌")

    one_task.title = body.title
    one_task.description = body.description
    one_task.is_completed = body.is_completed

    db.add(one_task)
    db.commit()
    db.refresh(one_task)

    return one_task

# --------- Task Complete -------
def task_complete(body:TaskComplete,task_id:int,db:Session, user:UserModel):
    one_task:TaskManager = db.get(TaskManager,task_id)
    if not one_task:
        raise HTTPException(status_code=404,detail="Task not found")
    if one_task.user_id != user["id"]:
        raise HTTPException(401, detail="You are not allowed for this Task Update!")
    
    one_task.is_completed = body.is_completed
 
    db.commit()
    db.refresh(one_task)

    return one_task

# ------------- Delete Task --------
def delete_task(task_id:int,db:Session, user):
    one_task:TaskManager = db.query(TaskManager).get(task_id)
    if not one_task:
        raise HTTPException(status_code=404,detail="Task Not Found")
    if one_task.user_id != user["id"]:
        raise HTTPException(status_code=401,detail="You can not Delete this Task!")
    db.delete(one_task)
    db.commit()

    return {
        "status":"Task Deleted Successfully"
    }