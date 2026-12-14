from unittest import mock

from django.test import SimpleTestCase, override_settings

from djinsight import tasks


class RedisDisabledTests(SimpleTestCase):
    def setUp(self):
        patcher = mock.patch.object(tasks, "_redis_client", None)
        patcher.start()
        self.addCleanup(patcher.stop)

    @override_settings(DJINSIGHT={"USE_REDIS": False})
    def test_process_page_views_is_noop_without_redis(self):
        with mock.patch("djinsight.providers.redis.RedisProvider") as provider:
            with self.assertNoLogs(tasks.logger, level="ERROR"):
                self.assertEqual(tasks.process_page_views(), 0)
        provider.assert_not_called()

    @override_settings(DJINSIGHT={"USE_REDIS": False})
    def test_get_redis_client_returns_none_when_disabled(self):
        with mock.patch("djinsight.providers.redis.RedisProvider") as provider:
            self.assertIsNone(tasks._get_redis_client())
        provider.assert_not_called()
