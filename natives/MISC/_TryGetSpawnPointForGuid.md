---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_SPAWN_POINT_FOR_GUID

```c
// 0xBDC5878F83A3A124
BOOL _TRY_GET_SPAWN_POINT_FOR_GUID(Entity p0, int p1, Any* p2, Any* p3, Any* p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04A96960",
 "calls": 4,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_SPAWN_POINT_FOR_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "144a99170 zeroes the outs, finds the guid's content entry (DAT_14a922c08), 141fc5960(entry, kind) finds a child component and returns its id or position/heading; scripts try kind 2 then 0."
}
```
