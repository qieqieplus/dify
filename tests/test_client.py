import unittest
from unittest.mock import MagicMock, patch

from dify_plugin_service import DifyPluginClient, PluginConfig


class TestDifyPluginClient(unittest.TestCase):
    def test_init(self):
        config = PluginConfig()
        client = DifyPluginClient(config)
        self.assertIsNotNone(client)

    @patch("dify_plugin_service.impl.base.BasePluginClient._request_with_plugin_daemon_response")
    def test_list_plugins(self, mock_request):
        mock_response = MagicMock()
        mock_response.list = []
        mock_request.return_value = mock_response
        config = PluginConfig()
        client = DifyPluginClient(config)
        client.list_plugins("test_tenant")
        mock_request.assert_called_once()

    @patch("dify_plugin_service.impl.base.BasePluginClient._request_with_plugin_daemon_response_stream")
    def test_invoke_tool(self, mock_request):
        mock_request.return_value = iter([])
        config = PluginConfig()
        client = DifyPluginClient(config)
        list(
            client.invoke(
                tenant_id="test_tenant",
                user_id="test_user",
                tool_provider="test_plugin/test_provider",
                tool_name="test_tool",
                credentials={},
                tool_parameters={},
            )
        )
        mock_request.assert_called_once()


if __name__ == "__main__":
    unittest.main()
