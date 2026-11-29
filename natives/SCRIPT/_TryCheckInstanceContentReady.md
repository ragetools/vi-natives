---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TRY_CHECK_INSTANCE_CONTENT_READY

```c
// 0x14DE7FE35905C6C5
BOOL _TRY_CHECK_INSTANCE_CONTENT_READY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A96690",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TRY_CHECK_INSTANCE_CONTENT_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Guid, bool) -> bool: 145b49a80 keys the guid (145258940), finds the instance record in DAT_14a922d08/d10 (141d67780), 142b2d320(record, bool, 1) returns its content state and the native returns state >= 5; gamemodes sets a failure flag when it is false; noun INSTANCE as in _IS_INSTANCE_VALID"
}
```
