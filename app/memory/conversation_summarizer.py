from openai import OpenAI

client = OpenAI()


class ConversationSummarizer:

    def summarize(self, messages: list):

        text = "\n".join(messages)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "Summarize this conversation into key facts."
                },
                {
                    "role": "user",
                    "content": text
                }
            ],
            temperature=0
        )

        return response.choices[0].message.content
