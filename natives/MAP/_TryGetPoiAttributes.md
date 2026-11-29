---
ns: MAP
confidence: rage.tools estimate low
---
## _TRY_GET_POI_ATTRIBUTES

```c
// 0xA438C806B972B667
BOOL _TRY_GET_POI_ATTRIBUTES(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E92A80",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MAP::_TRY_GET_POI_ATTRIBUTES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, &array) -> bool: copies a 24-byte array struct of hashes for the id (143e94bd0); the script tests membership of 0xE80AC57A/0x57CE3CD5/0xE76A7D90 to classify; a TRY_GET_ family of (int id, &out) getters in the run TEXT_LABEL_TO_STRING..UNPAUSE_SCRIPT_TIMER; the noun POI is not proven"
}
```
