from typing import TypedDict
from typing import List

class GraphState(TypedDict):

    user_query:str
    keyword:list[str]
    research_notes:str
    next_step:int
    review_feedback:str
    iterationcount:int
