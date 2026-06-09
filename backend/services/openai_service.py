from openai import OpenAI


class OpenAIServiceError(RuntimeError):
    pass


client = OpenAI()


def generate_response(prompt: str) -> str:
    try:
        response = client.responses.create(
            model="gpt-5",
            input=prompt,
        )

        return response.output_text

    except Exception as error:
        raise OpenAIServiceError(f"OpenAI service error: {error}") from error
