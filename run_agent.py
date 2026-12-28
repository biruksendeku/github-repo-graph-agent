import sys

from src.app import agent
from src.errors import BadRequestError


def main() -> int:
    try:
        result = agent.run(
            "Fetch the top 10 contributors for 'huggingface/smolagents' "
            "and create a bar graph of their contributions."
        )
    except BadRequestError as err:
        print(f"Bad Request Error: {err}")
        return 1
    except Exception as err:
        print(f"Unexpected Error: {err}")
        return 1
    else:
        print(f"Success: {result}")
        return 0


if __name__ == "__main__":
    sys.exit(main())
