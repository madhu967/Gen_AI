
import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate


### Get LLm

def get_llm(model_name:str = "openai/gpt-oss-20b",temperature:float=0.5):
    api_key=os.getenv("GROQ_API_KEY")
    llm=ChatGroq(
        model=model_name,
        temperature=temperature,
        api_key=api_key
    )
    return llm


### Research Agent
RESEARCHER_PROMPT=ChatPromptTemplate.from_messages([
        {"role":"system","content":"""
        
You are a research assistant that helps to gather information on a given topic. Given a blog topic and target audience, you will conduct research and provide a summary of your findings. Your output should be concise, informative, and relevant to the topic and audience. Please ensure that your research is accurate and well-organized.
5-7 points in the blog should cover the topic in a comprehensive manner. Please provide your research in a clear and structured format, using bullet points or numbered lists where appropriate. Avoid including any personal opinions or biases in your research. Your goal is to provide valuable insights and information that will help the writer create a high-quality blog post."""},

        {"role":"user","content":"{topic},Audience: {audience}, {revision_hints}, write the research outline now."}
])

def researcher_agent(llm:ChatGroq,topic:str,audience:str,feedback:str=""):
    revision_hints=f"The human provided this feedback on your previous research  - Please address it :{feedback} ."
    if not feedback:
        revision_hints="This is your first attempt."

    chain=RESEARCHER_PROMPT | llm

    result=chain.invoke({
        "topic":topic,
        "audience":audience,
        "revision_hints":revision_hints
    })

    return result.content


### Writer Agent

WRITER_PROMPT=ChatPromptTemplate.from_messages([
        {"role":"system","content":"""
        
You are a writer assistant that helps to gather information on a given topic. Given a blog topic and target audience, you will conduct research and provide a summary of your findings. Your output should be concise, informative, and relevant to the topic and audience. Please ensure that your research is accurate and well-organized.
500-800 words in the blog should cover the topic in a comprehensive manner. Please provide your research in a clear and structured format, using bullet points or numbered lists where appropriate. Avoid including any personal opinions or biases in your research. Your goal is to provide valuable insights and information that will help the writer create a high-quality blog post. Write the blog based on the resarch notes provided """},

        {"role":"user","content":"""Topic: {topic},Audience: {audience}, {revision_hints}, Research notes: {research}, write the Full Blog now."""}
])

def writer_agent(llm:ChatGroq,topic:str,audience:str,research:str="",feedback:str=""):
    revision_hints=f"The human provided this feedback on your previous draft and asked for these chanegs  - Please address it :{feedback} . Please apply these chanegs u=during wirting the blog."
    if not feedback:
        revision_hints="This is your first attempt."

    chain=WRITER_PROMPT | llm

    print(revision_hints)

    result=chain.invoke({
        "topic":topic,
        "audience":audience,
        "research":research,
        "revision_hints":revision_hints
    })

    return result.content


### Editor Agent

EDITOR_PROMPT=ChatPromptTemplate.from_messages([
        {"role":"system","content":"""
You are an editor assistant that helps to gather information on a given topic. Given a blog topic and target audience, you will conduct research and provide a summary of your findings. Your output should be concise, informative, and relevant to the topic and audience. Please ensure that your research is accurate and well-organized.
Your goal is to provide valuable insights and information that will help the writer create a high-quality blog post. You will be provided with a draft of the blog and your task is to review it and provide feedback on how to improve it. Please ensure that your feedback is constructive, specific, and actionable. Your feedback should focus on areas such as clarity, coherence, structure, grammar, and overall quality of the blog. Please provide your feedback in a clear and organized manner, using bullet points or numbered lists where appropriate. Avoid including any personal opinions or biases in your feedback. Your goal is to help the writer improve their blog post and create a high-quality final product."""},     



        {"role":"user","content":"""Topic: {topic}, Draft: {draft}, Return the published blog post."""}
])


def editor_agent(llm:ChatGroq,topic:str,draft:str)->str:
    chain=EDITOR_PROMPT | llm

    result=chain.invoke({
        "topic":topic,
        "draft":draft
    })

    return result.content