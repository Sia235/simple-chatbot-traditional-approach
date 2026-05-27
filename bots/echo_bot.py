from botbuilder.core import ActivityHandler, TurnContext

class EchoBot(ActivityHandler):

    async def on_message_activity(self, turn_context: TurnContext):

        user_message = turn_context.activity.text.lower()

        if user_message == "hello":
            reply = "Hi! Welcome to the chatbot."

        elif user_message == "help":
            reply = (
                "I can respond to hello, help, about, "
                "and reverse your text."
            )

        elif user_message == "about":
            reply = (
                "This is a traditional chatbot "
                "using Microsoft Bot Framework."
            )

        else:
            reply = user_message[::-1]

        await turn_context.send_activity(reply)