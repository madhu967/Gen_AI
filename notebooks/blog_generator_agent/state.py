
from pydantic import BaseModel

class BlogState(BaseModel):
    ###User Inputs
    topic:str=""
    audience:str="general readers"

    ##Research Output
    research:str=""
    research_feedback:str=""

    ### Writer Output
    draft:str=""
    draft_feedback:str=""

    ### Editor Output
    final_blog:str=""

    ### Metadata
    revision_count:int=0