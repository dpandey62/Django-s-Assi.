from django.test import TestCase, Client
from .models import Item

class SignalsTestCase(TestCase):
    def setUp(self):
        self.client = Client()

    def test_sync_signal_blocks(self):
        response = self.client.get('/sync-test/')
        self.assertEqual(response.status_code, 200)
        # item created
        self.assertTrue(Item.objects.filter(name='sync_test_item').exists())

    def test_thread_signal_same_thread(self):
        response = self.client.get('/thread-test/')
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Item.objects.filter(name='thread_test_item').exists())

    def test_transaction_signal_rolls_back(self):
        response = self.client.get('/transaction-test/')
        self.assertEqual(response.status_code, 200)
        # because signal raised and view wrapped in atomic, no item with special name should persist
        self.assertFalse(Item.objects.filter(name='__RAISE_IN_SIGNAL__').exists())
