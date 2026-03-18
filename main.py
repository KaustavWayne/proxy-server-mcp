# from fastmcp import Client
# from fastmcp.client.auth import BearerAuth
# from fastmcp.server import create_proxy

# # 1. We are putting the token directly in the auth object
# client = Client(
#     "https://overall-jade-guineafowl.fastmcp.app/mcp",
#     auth=BearerAuth(token="fmcp_vAR9kNJ3PQccJmzhtHy7aIxVBZfXMlAtA0I49tRgXbY")
# )

# # 2. Create the proxy using this authenticated client
# mcp = create_proxy(client, name="Kaustav Expense Tracker")

# if __name__ == "__main__":
#     mcp.run()

import os
from dotenv import load_dotenv
from fastmcp import Client
from fastmcp.client.auth import BearerAuth
from fastmcp.server import create_proxy

# 1. Load variables from .env file
load_dotenv()

# 2. Get the token from the environment
# It will look for FASTMCP_TOKEN in your .env file
token = os.getenv("FASTMCP_TOKEN")

# 3. Create the authenticated client using the variable
client = Client(
    "https://overall-jade-guineafowl.fastmcp.app/mcp",
    auth=BearerAuth(token=token)
)

# 4. Create the proxy using this authenticated client
mcp = create_proxy(client, name="Kaustav Expense Tracker")

if __name__ == "__main__":
    mcp.run()