---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TRY_GET_GUID_CONTENT_INDEX

```c
// 0x2F6D5909FD4B7B21
BOOL _TRY_GET_GUID_CONTENT_INDEX(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A967D0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TRY_GET_GUID_CONTENT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Guid, &int16) -> bool: 141712360 looks the guid up in DAT_14a922d08 or DAT_14a922d90, then the content map DAT_14a922c10, checks the entry type byte +0x20 (1452d2e40) and writes word +8; the value is passed to 0x264B and compared for a minimum; must sort after _TRY_GET_COOLDOWN_EXPIRY_TIME and before 0x21B2"
}
```
