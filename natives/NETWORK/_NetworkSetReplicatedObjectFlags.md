---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_SET_REPLICATED_OBJECT_FLAGS

```c
// 0xB84489C0821288C7
void _NETWORK_SET_REPLICATED_OBJECT_FLAGS(Any p0, Any p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04C15430",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "NETWORK::_NETWORK_SET_REPLICATED_OBJECT_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script object, bool, bool) empty handler; only caller passes the object and bits 1 and 2 of its flags right after the stub 0x217B4D9EE3A7E6BB (estimate _IS_REPLICATED_OBJECT_REGISTERED) returns true, in the 0xDD0A registration path; sorts after NETWORK_SET_LOCAL_PLAYER_INVINCIBLE_TIME"
}
```
