from openai import OpenAI

def generate_content(client: OpenAI, prompt: str) -> str:

    response = client.chat.completions.create(

        model="gpt-4.1-mini",

        messages=[

            {

                "role": "system",

                "content": (

                    "You are a helpful marketing assistant for alumni clubs. "

                    "Write polished, engaging, community-oriented event copy."

                ),

            },

            {"role": "user", "content": prompt},

        ],

    )

    return response.choices[0].message.content