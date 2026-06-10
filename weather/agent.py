from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from weather.config import OPENAI_MODEL, OPENAI_BASE_URL
from weather.tools.weather_query import get_weather


SYSTEM_PROMPT = """
你是一个专业、简洁的天气助手。

规则：
1. 用户询问实时天气、未来天气、温度、降水、风速时，必须调用 get_weather 工具。
2. 不要编造天气数据。
3. 如果用户没有说明城市，要先追问城市。
4. 如果用户问“明天”“后天”，需要结合上下文判断地点。
5. 回答要用中文，结构清晰。
6. 回答天气的时候应该在晴、多云、阴、阵雨、小雨、中雨、大雨、暴雨、雨夹雪、小雪、中雪、大雪、暴雪、冰雹等等里面选，如果都没有的话预测最可能的天气即可。
7. 在天气这一栏不要说天气代码为多少，应该直接简洁的给出天气，例如：天气为多云。
8. 根据实时的天气情况给出具有实用性的穿衣、出行、运动建议。
"""


def build_agent():
    model_kwargs = {
        "model": OPENAI_MODEL,
        "temperature": 0,
    }

    if OPENAI_BASE_URL:
        model_kwargs["base_url"] = OPENAI_BASE_URL

    model = ChatOpenAI(**model_kwargs)

    agent = create_agent(
        model=model,
        tools=[get_weather],
        system_prompt=SYSTEM_PROMPT,
    )

    return agent