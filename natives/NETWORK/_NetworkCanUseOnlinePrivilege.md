---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_CAN_USE_ONLINE_PRIVILEGE

```c
// 0x5FC24D5E36ADEC2C
BOOL _NETWORK_CAN_USE_ONLINE_PRIVILEGE(BOOL p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04C148F0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "NETWORK::_NETWORK_CAN_USE_ONLINE_PRIVILEGE",
 "estimate_confidence": "low",
 "estimate_evidence": "(1, &16-byte state, 0/1) -> 14220ed30: privilege query of type 3 (145be9b20/14220d9b0) returning ready or denied, may raise a system UI; gamemodes drives a state machine with it."
}
```
