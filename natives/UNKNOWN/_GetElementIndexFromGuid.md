---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_ELEMENT_INDEX_FROM_GUID

```c
// 0x88F0FDBEF5048BA8
int _GET_ELEMENT_INDEX_FROM_GUID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82EE0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "UNKNOWN::_GET_ELEMENT_INDEX_FROM_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Guid) -> int16: 145258940 keys the guid, looked up in hash map DAT_14a922cf8/d00 (0x110-byte groups), returns entry +0x18 as a short, 0 when absent; the map sits beside the content-item map DAT_14a922c08; noun unknown; between GET_DRIVER_OF_VEHICLE and _GET_ENTITY_ATTACHED_TO_ANY_HOOK"
}
```
