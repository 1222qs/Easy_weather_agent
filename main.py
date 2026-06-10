from weather.agent import build_agent
from weather.memory import get_messages, save_messages


def main():
    agent = build_agent()
    session_id = "default"

    print("天气 Agent 已启动。输入 exit 退出。")

    while True:
        user_input = input("\n你：").strip()

        if user_input.lower() in {"exit", "quit", "q"}:
            break

        messages = get_messages(session_id)
        messages.append(
            {
                "role": "user",
                "content": user_input,
            }
        )

        result = agent.invoke({"messages": messages})

        new_messages = result["messages"]
        save_messages(session_id, new_messages)

        answer = new_messages[-1].content
        print(f"\nAgent：{answer}")


if __name__ == "__main__":
    main()