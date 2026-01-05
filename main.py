from agent.graph import agent

if __name__ == "__main__":
    print("\n AI App Builder Started\n")

    user_prompt = input("Describe the app you want to build:\n> ")

    result = agent.invoke(
        {"user_prompt": user_prompt},
        config={"recursion_limit": 50}
    )

    print("\n GENERATION COMPLETE\n")
    print(result)
