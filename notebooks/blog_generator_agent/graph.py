from langgraph.graph import StateGraph,START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt,Command
from typing import Literal
from state import BlogState
from agents import researcher_agent, writer_agent,get_llm,editor_agent


MAX_REVISIONS=3

### Node- Edges
### Defining the Nodes



def research_node(state:BlogState):
    """Researcher Agent generates (or revises) the reserach outline"""
    llm=get_llm()
    
    research_data=researcher_agent(
        llm=llm,
        topic=state.topic,
        audience=state.audience,
        feedback=state.research_feedback
    )
    state.research=research_data
    state.revision_feedback=""
    return state




def human_review_research_node(state:BlogState):
    """Pause and ask the human to approve the resaerch or send the feedback for revision"""
    # This is a placeholder for the actual human review logic
    decision=interrupt({
        "stage":"researcher_review",
        "research":state.research,
        "instructions":(
            "Reply with 'approve' to approve the research or provide feedback for revision."
        )
    })

    if isinstance(decision,dict):
        action=decision.get("action","approve")
        feedback=decision.get("feedback","")
    else:
        text=str(decision)
        action="approve" if text.lower() in ["approve","yes"] else "revise"
        feedback = "" if action=="approve" else text

    state.research_feedback=feedback
    return state




def writer_node(state:BlogState):
    """Writer Agent generates (or revises) the blog draft"""
    llm=get_llm()

    draft_data=writer_agent(
        llm=llm,
        topic=state.topic,
        audience=state.audience,
        feedback=state.draft_feedback
    )

    state.draft=draft_data
    state.draft_feedback=""
    
    return state    



def human_review_draft_node(state:BlogState):
    """Pause and ask the human to approve the draft or send the feedback for revision"""
    # This is a placeholder for the actual human review logic
    decision=interrupt({
        "stage":"draft_review",
        "draft":state.draft,
        "instructions":(
            "Reply with 'approve' to approve the draft or provide feedback for revision."
        )
    })

    if isinstance(decision,dict):
        action=decision.get("action","approve")
        feedback=decision.get("feedback","")
    else:
        text=str(decision)
        action="approve" if text.lower() in ["approve","yes"] else "revise"
        feedback = "" if action=="approve" else text

    state.draft_feedback=feedback
    return state


def editor_node(state:BlogState):
    """Editor Agent reviews and finalizes the blog"""
    llm=get_llm()

    final=editor_agent(
        llm=llm,
        topic=state.topic,
        draft=state.draft
    )
    state.final=final
    return state


### Conditional Edges
def route_after_research_review(state:BlogState):
    if state.research_feedback:
        # If feedback is provided, route back to the researcher node for revision
        return "research"
    else:
        # If approved, route to the writer node
        return "writer"

def route_after_draft_review(state:BlogState)->Literal["edit","writer"]:
    if state.draft_feedback and state.revision_count < MAX_REVISIONS:
        # If feedback is provided, route back to the writer node for revision
        return "writer"
    else:
        # If approved, route to the editor node
        return "editor"


### Build and complie the graph
def build_blog_graph():
    builder=StateGraph(BlogState)

    builder.add_node("research",research_node)
    builder.add_node("review_research",human_review_research_node)
    builder.add_node("writer",writer_node)
    builder.add_node("review_draft",human_review_draft_node)
    builder.add_node("edit",editor_node)

    builder.add_edge(START,"research")
    builder.add_edge("research","review_research")
    builder.add_conditional_edges("review_research",route_after_research_review,
                                  {"research":"research",
                                   "writer":"writer"
                                  })
    builder.add_edge("writer","review_draft")
    builder.add_conditional_edges("review_draft",route_after_draft_review,
                                  {"writer":"writer",
                                   "edit":"edit"
                                  })
    builder.add_edge("edit",END)

    GRAPH=builder.compile(checkpointer=InMemorySaver())
    return GRAPH