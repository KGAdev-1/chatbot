import json
import time
from channels.generic.websocket import WebsocketConsumer
from chatterbot import ChatBot
from chatterbot.ext.django_chatterbot import settings
from chat.models import ChatStat  # Import the new model
from django.utils import timezone  # Import timezone to get the current time

class ChatConsumer(WebsocketConsumer):
    def connect(self):
        self.accept()  # Accept the WebSocket connection

        # Initialize variables to track stats
        self.message_count = 0
        self.total_response_time = 0

    def receive(self, text_data):
        start_time = time.time()  # Start timing the response

        text_data_json = json.loads(text_data)
        user_message = text_data_json["text"]

        # Create a ChatterBot instance and get a response
        chatterbot = ChatBot(**settings.CHATTERBOT)
        response = chatterbot.get_response(user_message)
        response_data = response.serialize()

        # End timing the response
        end_time = time.time()
        response_time = end_time - start_time  # Calculate the response time

        # Update the message count and total response time
        self.message_count += 1
        self.total_response_time += response_time

        # Calculate average response time
        avg_response_time = self.total_response_time / self.message_count

        # Save the stats to the database after each message
        ChatStat.objects.create(
            created_at=timezone.now(),  # Set the current time for created_at
            message_count=self.message_count,
            avg_response_time=avg_response_time
        )

        # Send response back to the WebSocket client
        self.send(text_data=json.dumps({
            "text": response_data["text"],
            "source": "bot",
            "message_count": self.message_count,
            "avg_response_time": avg_response_time
        }))