---
ns: OBJECT
confidence: rage.tools estimate low
---
## _UNREGISTER_DOOR_EVENT_HANDLER

```c
// 0xCBD31FB762AAE2C8
void _UNREGISTER_DOOR_EVENT_HANDLER(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD9D10",
 "calls": 41,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_UNREGISTER_DOOR_EVENT_HANDLER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (64-bit door id): 0x142c17070 -> 0x140bed0c0 removes the entry from list DAT_147c22a40 that adder 0x8D486C72956C89A0 fills; dispatched by 0x145ec5080 (door +0x27 count, entity +0x2c); event unknown"
}
```
