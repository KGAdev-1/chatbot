from django.shortcuts import render
from django.db import connection
import plotly
import plotly.express as px
import pandas as pd
import json
from django.utils import timezone
from datetime import timedelta
from django.db.models import Sum, Avg
from django.db.models.functions import TruncDate 
from chat.models import ChatStat

from django.views.generic import TemplateView

from chat import models

class ChatView(TemplateView):
    template_name: str = "chat/chat.html"

def get_message_data():
    # Calculate the date for one week ago
    one_week_ago = timezone.now() - timedelta(days=7)

    # Use Django ORM to filter and aggregate data
    data = (
        ChatStat.objects
        .filter(created_at__gte=one_week_ago)
        .annotate(day=TruncDate('created_at'))  # Truncate to date
        .values('day')
        .annotate(
            message_count=Sum('message_count'),
            avg_response_time=Avg('avg_response_time')
        )
        .order_by('-day')
    )

    # Convert to DataFrame for easier manipulation
    df = pd.DataFrame(list(data))
    df['day'] = pd.to_datetime(df['day'])  # Convert 'day' to datetime
    print(df.isnull().sum())  # Check for NaN values in the DataFrame
    df = df.fillna(0) # Replace NaN with 0, or use df.dropna() to remove them
    print(df.dtypes)
    print(df) 

    return df


def dashboard(request):
    # Fetch real data from the SQLite database
    df = get_message_data()

    # If no data is available, create empty charts
    if df.empty:
        df = pd.DataFrame({
            'day': ['2024-12-17', '2024-12-17', '2024-12-17', '2024-12-17'],  # Change 'time' to 'day'
            'message_count': [50, 80, 65, 90],
            'avg_response_time': [1.2, 1.5, 1.3, 1.8]
        })

    # Create a bar chart for message frequency per day
    fig_messages = px.bar(df, x='day', y='message_count', title="Messages Per Day", labels={'message_count': 'Number of Messages'})
    fig_messages_json = json.dumps(fig_messages, cls=plotly.utils.PlotlyJSONEncoder)

    # Create a line chart for response time over time
    fig_response_time = px.line(df, x='day', y='avg_response_time', title="Bot Response Time Over Time", labels={'avg_response_time': 'Response Time (seconds)'})
    fig_response_time_json = json.dumps(fig_response_time, cls=plotly.utils.PlotlyJSONEncoder)

    # Render the charts to the frontend
    return render(request, 'chat/dashboard.html', {
        'fig_messages_json': fig_messages_json,
        'fig_response_time_json': fig_response_time_json
    })
