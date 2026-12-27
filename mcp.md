#agent in center
# - interactc with llm
# - has access to tool, dtb ...
# - asks llm what steps to do next, decision making
# MCP => guide for LLM to choose right tool, api, 3rd party ...
#       => has context to each tool

# Client / server architecture
- agent uses MCP clinet to interact with server
- mcp client is emmbeded in agent (claude, cursor)
- protocol exposes in json schema:
 -> list of tools
 -> has resource paths to resources (md files) 
 -> has prompts

JSON - RPC protocol
rpc - remote procedure call
    - defines how client calls server (what and how to do)
    - fe calls method with name,params
    - server responds with result, error 
transport - via http, stdio

MCP CLIENT:
has:
- root
- sampling
- elicitation

MCP inspector
- npx @modelcontextprotocol/inspector