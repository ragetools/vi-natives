---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_ACTIVE_OF_TYPE_WITH_FILTER

```c
// 0xDC541B712B2C9D03
Any _TAG_GET_ACTIVE_OF_TYPE_WITH_FILTER(unsigned int p0, Any p1, Any p2, Any p3, Any p4);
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
 "rva": "0x04466360",
 "calls": 64,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_ACTIVE_OF_TYPE_WITH_FILTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (record type hash, 4-cell filter) -> 141c02f00 returns a managed array of entries over the script scopes; scripts pass 0x34D90761 (ped) and feed entry[2] (a tag) to _TAG_GET_PED; noun chosen to sort between FLUSH_DEACTIVATED_SCOPES and GET_AREA"
}
```
