from langgraph.graph import StateGraph,START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt,Command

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
