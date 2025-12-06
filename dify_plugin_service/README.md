# Dify Plugin Service

A standalone client for interacting with a Dify plugin daemon.

## Installation

```bash
pip install -e .
```

## Usage

First, create a `PluginConfig` object with the URL and API key of your Dify plugin daemon.

```python
from dify_plugin_service import DifyPluginClient, PluginConfig

config = PluginConfig(
    url="http://localhost:5002",
    key="plugin-api-key",
)
```

Then, create a `DifyPluginClient` instance.

```python
client = DifyPluginClient(config)
```

Now you can use the client to interact with the plugin daemon.

### List Plugins

```python
tenant_id = "your-tenant-id"
plugins = client.list_plugins(tenant_id)

for plugin in plugins:
    print(plugin.identity.name)
```

### Invoke a Tool

```python
tool_provider = "plugin_id/provider_name"  # e.g., "dify-tools/google-search"
tool_name = "search"
tool_parameters = {"query": "hello world"}
credentials = {}

response_stream = client.invoke(
    tenant_id=tenant_id,
    user_id="your-user-id",
    tool_provider=tool_provider,
    tool_name=tool_name,
    credentials=credentials,
    tool_parameters=tool_parameters,
)

for message in response_stream:
    if message.type == "text":
        print(message.message.text, end="")
    elif message.type == "json":
        print(message.message.json)
```
