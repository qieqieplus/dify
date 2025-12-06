import os
from dify_plugin_service import DifyPluginClient, PluginConfig

# 1. Create a plugin config
config = PluginConfig(
    url=os.environ.get("DIFY_PLUGIN_DAEMON_URL", "http://localhost:5002"),
    key=os.environ.get("DIFY_PLUGIN_DAEMON_KEY", "plugin-api-key"),
)

# 2. Create a Dify plugin client
client = DifyPluginClient(config)

# 3. List all plugins for a tenant
tenant_id = "your-tenant-id"
plugins = client.list_plugins(tenant_id)

print("Available plugins:")
for plugin in plugins:
    print(f"- {plugin.identity.name}")

# 4. Invoke a tool
if plugins:
    # Replace with your actual tool provider, tool name, and parameters
    tool_provider = "plugin_id/provider_name"  # e.g., "dify-tools/google-search"
    tool_name = "search"
    tool_parameters = {"query": "hello world"}

    # You may need to provide credentials depending on the tool
    credentials = {}

    try:
        response_stream = client.invoke(
            tenant_id=tenant_id,
            user_id="your-user-id",
            tool_provider=tool_provider,
            tool_name=tool_name,
            credentials=credentials,
            tool_parameters=tool_parameters,
        )

        print(f"\nInvoking tool: {tool_provider}/{tool_name}")
        for message in response_stream:
            if message.type == "text":
                print(message.message.text, end="")
            elif message.type == "json":
                print(message.message.json)

    except Exception as e:
        print(f"\nError invoking tool: {e}")
