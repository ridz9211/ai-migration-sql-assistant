#from llm_client import call_llm

#if __name__ == "__main__":
#    prompt = "Generate Snowflake SQL to get total sales by month for 2024"
#    print(call_llm(prompt))

import sys
from llm_client import call_llm

def get_user_prompt():
    if len(sys.argv) > 1:
        return " ".join(sys.argv[1:])
    else:
        print("Enter your SQL generation request:")
        return input("> ")

if __name__ == "__main__":
    prompt = get_user_prompt()
    result = call_llm(prompt)
    print("\nGenerated SQL:\n")
    print(result)
