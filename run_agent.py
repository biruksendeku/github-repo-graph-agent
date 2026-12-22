from src.app import agent
from src.errors import BadRequestError

try:
    result = agent.run(
        "Fetch the top 10 contributors for 'huggingface/smolagents' "
        "and create a bar graph of their contributions."
    )

except BadRequestError as err:
    print(f"Bad Request Error: {err}")

except Exception as err:
    print(f"Unexpected Error: {err}")

else:
    print(f"Success: {result}")
