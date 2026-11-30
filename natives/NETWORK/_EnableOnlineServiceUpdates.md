---
ns: NETWORK
confidence: rage.tools estimate low
---
## _ENABLE_ONLINE_SERVICE_UPDATES

```c
// 0xC3144654613674A9
void _ENABLE_ONLINE_SERVICE_UPDATES(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C13020",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "NETWORK::_ENABLE_ONLINE_SERVICE_UPDATES",
 "estimate_confidence": "low",
 "estimate_evidence": "bool -> 1458f1020: stores byte DAT_14aad5eaa; when switched on and the local profile is signed in, sets streaming request 0x4b1 on manager 14aad4500 and notifies 149df7870; shared.cs calls (0) on entry and (1) on exit of a UI method."
}
```
