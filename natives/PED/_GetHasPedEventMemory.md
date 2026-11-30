---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _GET_HAS_PED_EVENT_MEMORY

```c
// 0x9F5C423BCDBE8347
BOOL _GET_HAS_PED_EVENT_MEMORY(Ped p0, int eventType);
```

## Parameters
* **p0**:
* **eventType**:

## Return value

## Research
```json
{
 "rva": "0x04BCAF80",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "ped intelligence comp FUN_144f3aef0 +0x4d0 per-type record (+4+type*0xc) nonzero; shares helpers with _GET_PED_HAS_EVENT_MEMORY_WITHIN_TIME; script tests type 27 beside _GET_HAS_PED_RECEIVED_EVENT",
 "estimate": "PED::_GET_HAS_PED_EVENT_MEMORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, type) -> bool: ped intelligence FUN_144f3aef0 +0x4d0, FUN_14068e110(type) nonzero (a per-type time record); 0x8576 reads the same record with a window; types 27, 97; the received-event natives beside it use intel+0x10 instead; 'event memory' is RDR2 vocabulary"
}
```
