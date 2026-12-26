from langgraph.graph import StateGraph,START,END
from typing import TypedDict

class StudentState(TypedDict):
    name:str
    python:int
    java:int
    sql:int
    average:float
    result:str

def calculate_average(state:StudentState):
    average=(
        state["python"]+state["java"]+state["sql"]
    )/3
    return {"average":average}

def evaluate_performance(state:StudentState):
    if state["average"]>=80:
        result="Excellent"
    elif state["average"]>=60:
        result="Average"
    else:
        result="Needs Improvement"
    return {"result":result}

graph=StateGraph(StudentState)
graph.add_node("calculate",calculate_average)
graph.add_node("evaluate",evaluate_performance)
graph.add_edge(START,"calculate")
graph.add_edge("calculate","evaluate")
graph.add_edge("evaluate",END)

app=graph.compile()

result=app.invoke({
    "name":"Subha",
    "python":83,
    "java":96,
    "sql":90,
    "average":0,
    "result":""
})
print("Student Name:",result["name"])
print("Average:",result["average"])
print("Performance:",result["result"])