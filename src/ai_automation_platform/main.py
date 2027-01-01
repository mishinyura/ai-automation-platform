from .agent import Agent


def main():
    agent = Agent()

    while True:
        user_input = input("\nYou: ").strip()

        if user_input == "exit":
            break

        if not user_input:
            continue

        try:
            result = agent.run(user_input)
            print(f"\nAI: {result}")

        except Exception as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()