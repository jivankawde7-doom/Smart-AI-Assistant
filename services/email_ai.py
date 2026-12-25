
from langchain_core.output_parsers import StrOutputParser
from schemas.email_schema import EmailAnalysis
from prompts.email_prompts import ANALYSIS_PROMPT

from services.llm import get_llm
from prompts.email_prompts import (
    SUMMARY_PROMPT,
    REPLY_PROMPT
)

def summarize_email(email):
    llm = get_llm()

    chain = SUMMARY_PROMPT | llm | StrOutputParser()

    return chain.invoke({"email": email})


def generate_reply(email, instructions):
    llm = get_llm()

    chain = REPLY_PROMPT | llm | StrOutputParser()

    return chain.invoke({
        "email": email,
        "instructions": instructions
    })



def analyze_email(email):

    llm = get_llm()

    structured_llm = llm.with_structured_output(
        EmailAnalysis
    )

    chain = ANALYSIS_PROMPT | structured_llm

    result = chain.invoke({
        "email": email
    })

    return result
