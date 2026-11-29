---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_RESPONSE_POSITION_OF_INCIDENT

```c
// 0xB64F9880642AC1D1
BOOL _GET_RESPONSE_POSITION_OF_INCIDENT(int p0, Any p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E87680",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_GET_RESPONSE_POSITION_OF_INCIDENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incidentId, &vector, includeInactive) -> bool: FUN_141397390 incident; unless arg3, vfunc +0x88 true returns false; walks incident list +0x18 (count word +0x20), first entry whose handle (+0x58) resolves in pool DAT_14abb6918 with +0x84 == 7 gives 16 bytes at +0x7f0 to out; airportheistarmouredtruck then _GET_ENTITIES_NEAR_POINT(out, 40)"
}
```
