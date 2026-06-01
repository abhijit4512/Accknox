import threading
from django.db import transaction
from django.db.models.signals import post_save
from django.test import TransactionTestCase
from .models import SampleModel


class SignalBehaviorTests(TransactionTestCase):
    def test_signals_execute_synchronously(self):
        calls = []

        def handler(sender, instance, created, **kwargs):
            calls.append("signal ran")

        post_save.connect(handler, sender=SampleModel, dispatch_uid="sync-test")
        SampleModel.objects.create(name="sync")
        post_save.disconnect(handler, sender=SampleModel, dispatch_uid="sync-test")

        self.assertEqual(calls, ["signal ran"])

    def test_signals_run_in_same_thread(self):
        thread_ids = {}

        def handler(sender, instance, created, **kwargs):
            thread_ids["signal"] = threading.get_ident()

        post_save.connect(handler, sender=SampleModel, dispatch_uid="thread-test")
        caller_thread = threading.get_ident()
        SampleModel.objects.create(name="thread")
        post_save.disconnect(handler, sender=SampleModel, dispatch_uid="thread-test")

        self.assertEqual(thread_ids["signal"], caller_thread)

    def test_signals_run_in_same_transaction(self):
        def handler(sender, instance, created, **kwargs):
            raise RuntimeError("rollback inside signal")

        post_save.connect(handler, sender=SampleModel, dispatch_uid="transaction-test")

        with self.assertRaises(RuntimeError):
            with transaction.atomic():
                SampleModel.objects.create(name="transaction")

        post_save.disconnect(handler, sender=SampleModel, dispatch_uid="transaction-test")
        self.assertEqual(SampleModel.objects.count(), 0)
