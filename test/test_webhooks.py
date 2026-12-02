import unittest
from unittest.mock import patch

from Monei import (
    CreateWebhookRequest,
    MoneiClient,
    UpdateWebhookRequest,
    WebhookEventTypes,
    WebhooksApi,
)
from Monei.api_client import ApiClient
from test.test_subscriptions_preview import _response


WEBHOOK_ID = "a4e1d1dd-e0c2-4f7a-a2b1-2b0f1f9b6b1e"
WEBHOOK_URL = "https://example.com/webhooks/monei"
WEBHOOK = {
    "id": WEBHOOK_ID,
    "url": WEBHOOK_URL,
    "eventTypes": ["CHARGE_SUCCEEDED"],
    "enabled": True,
    "createdAt": 1790000000,
}


class TestWebhooks(unittest.TestCase):
    def setUp(self):
        self.monei = MoneiClient(api_key="test_api_key")

    @patch.object(ApiClient, "request")
    def test_create_uses_server_default_and_returns_signing_secret(self, request):
        request.return_value = _response(dict(WEBHOOK, signingSecret="whsec_test"))

        webhook = self.monei.webhooks.create(
            CreateWebhookRequest(
                url=WEBHOOK_URL,
                event_types=WebhookEventTypes(["CHARGE_SUCCEEDED"]),
            )
        )

        self.assertIsInstance(self.monei.Webhooks, WebhooksApi)
        self.assertIs(self.monei.webhooks, self.monei.Webhooks)
        method, url = request.call_args.args[:2]
        self.assertEqual(method, "POST")
        self.assertTrue(url.endswith("/webhooks"))
        self.assertEqual(
            request.call_args.kwargs["body"],
            {"url": WEBHOOK_URL, "eventTypes": ["CHARGE_SUCCEEDED"]},
        )
        self.assertEqual(webhook.signing_secret, "whsec_test")

    @patch.object(ApiClient, "request")
    def test_list_returns_webhook_items(self, request):
        request.return_value = _response({"items": [WEBHOOK]})

        webhooks = self.monei.webhooks.list()

        method, url = request.call_args.args[:2]
        self.assertEqual(method, "GET")
        self.assertTrue(url.endswith("/webhooks"))
        self.assertEqual([webhook.id for webhook in webhooks.items], [WEBHOOK_ID])

    @patch.object(ApiClient, "request")
    def test_update_sends_all_fields_and_can_disable_a_webhook(self, request):
        request.return_value = _response(dict(WEBHOOK, enabled=False))

        webhook = self.monei.webhooks.update(
            WEBHOOK_ID,
            UpdateWebhookRequest(
                url=WEBHOOK_URL,
                event_types=WebhookEventTypes(["CHARGE_SUCCEEDED"]),
                enabled=False,
            ),
        )

        method, url = request.call_args.args[:2]
        self.assertEqual(method, "PUT")
        self.assertTrue(url.endswith(f"/webhooks/{WEBHOOK_ID}"))
        self.assertEqual(
            request.call_args.kwargs["body"],
            {
                "url": WEBHOOK_URL,
                "eventTypes": ["CHARGE_SUCCEEDED"],
                "enabled": False,
            },
        )
        self.assertIs(webhook.enabled, False)

    def test_update_requires_enabled(self):
        with self.assertRaisesRegex(TypeError, "enabled"):
            UpdateWebhookRequest(
                url=WEBHOOK_URL,
                event_types=WebhookEventTypes(["CHARGE_SUCCEEDED"]),
            )

    @patch.object(ApiClient, "request")
    def test_delete_uses_the_webhook_id_and_returns_success(self, request):
        request.return_value = _response({"success": True})

        deleted_webhook = self.monei.webhooks.delete(WEBHOOK_ID)

        method, url = request.call_args.args[:2]
        self.assertEqual(method, "DELETE")
        self.assertTrue(url.endswith(f"/webhooks/{WEBHOOK_ID}"))
        self.assertIs(deleted_webhook.success, True)
