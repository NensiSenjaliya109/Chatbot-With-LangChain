import requests
from langserve import RemoteRunnable

# Method 1: Using Langserve's RemoteRunnable (Recommended for Langchain)
# This treats the remote API exactly like a local Langchain object
print("--- Using RemoteRunnable ---")
remote_chain = RemoteRunnable("http://localhost:8000/joke/")

# Ask the user for a dynamic topic instead of hardcoding "dogs"
user_topic = input("Enter a topic for a joke (RemoteRunnable): ")

response = remote_chain.invoke({"topic": user_topic})
print(response.content)

print("\n--- Using Standard requests ---")
# Method 2: Using standard Python requests if you don't want to use Langchain on the client
user_topic_2 = input("Enter another topic (requests): ")

response = requests.post(
    "http://localhost:8000/joke/invoke",
    json={"input": {"topic": user_topic_2}}
)
print(response.json()['output']['content'])