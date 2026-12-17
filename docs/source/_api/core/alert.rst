Alert (removed)
===============

.. deprecated:: 2.0.0
   The alerts were removed from the AIR-Core API and are now automations (:doc:`automation`). Every method of these
   classes that called the API raises :obj:`aircore.error.DeepintAlertsRemovedError`, naming its replacement.

.. autoclass:: aircore.core.Alert
   :exclude-members:
   :members:

.. autoclass:: aircore.core.AlertType
   :exclude-members:
   :members:

.. autoclass:: aircore.core.alert.AlertInfo
   :exclude-members:
   :members:

.. autoclass:: aircore.core.alert.AlertInstances
   :exclude-members:
   :members:

.. autoclass:: aircore.core.alert.AlertWebhook
   :exclude-members:
   :members:
