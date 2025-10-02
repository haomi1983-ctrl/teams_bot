from flask import Flask, request, Response
from botbuilder.core import BotFrameworkAdapter, BotFrameworkAdapterSettings, TurnContext
from botbuilder.schema import Activity
from bot import DocBot
import asyncio

app = Flask(__name__)
loop = asyncio.get_event_loop()

adapter_settings = BotFrameworkAdapterSettings("MicrosoftAppId", "MicrosoftAppPassword")
adapter = BotFrameworkAdapter(adapter_settings)
bot = DocBot()

@app.route("/api/messages", methods=["POST"])
def messages():
    if "application/json" in request.headers["Content-Type"]:
        body = request.json
    else:
        return Response(status=415)

    activity = Activity().deserialize(body)

    async def call_bot():
        await adapter.process_activity(activity, "", bot.on_turn)

    task = loop.create_task(call_bot())
    loop.run_until_complete(task)
    return Response(status=202)
