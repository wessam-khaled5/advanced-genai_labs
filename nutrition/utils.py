import base64
from langchain_core.messages import ToolMessage, RemoveMessage

def trim_messages(state):
    """
    Trims tool and empty messages to optimize context and token usage.
    This function filters out messages to stay within model limits.
    """
   
    trimmed = [msg for msg in state["messages"] if isinstance(msg, ToolMessage) or msg.content == ""]
    return {"messages": [RemoveMessage(id=m.id) for m in trimmed]}

def encode_image(image_file):
    """
    Converts an uploaded image file into a base64 encoded string.
    This is required for multi-modal processing with GPT-4o.
    """
    return base64.b64encode(image_file.read()).decode("utf-8")