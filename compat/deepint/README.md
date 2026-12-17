# deepint (previous name of aircore-sdk)

The AIR-Core SDK for Python is now published as [`aircore-sdk`](https://pypi.org/project/aircore-sdk/) and imported as `aircore`:

```bash
python3 -m pip install aircore-sdk
```

```python
import aircore
```

This distribution only installs `aircore-sdk` and keeps `import deepint` working as an alias of `aircore` (it emits a `DeprecationWarning`). Change your requirements to `aircore-sdk` and your imports to `aircore` when you can.
