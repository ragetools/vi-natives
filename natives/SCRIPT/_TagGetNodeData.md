---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_NODE_DATA

```c
// 0xA84D8DCE8C50DBB3
BOOL _TAG_GET_NODE_DATA(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04466C30",
 "calls": 4309,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_NODE_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14582e710 -> 141adaca0(mgr, tag, scope, 0) copies a 48-byte record to arg3 and returns found: the (tag, scope, &out) shape of shipped _TAG_GET_VEHICLE_DATA / _TAG_GET_VOLUME_DATA, so the _DATA form holds; the type word must sort between NAME_OF_ENTITY and PED and is a guess (first vector used as a position)"
}
```
