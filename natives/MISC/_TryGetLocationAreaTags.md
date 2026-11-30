---
ns: MISC
aliases: ["_TRY_GET_POI_ATTRIBUTES"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_AREA_TAGS

```c
// 0xA438C806B972B667
BOOL _TRY_GET_LOCATION_AREA_TAGS(int p0, Any* p1);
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
 "estimate": "MISC::_TRY_GET_LOCATION_AREA_TAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "Wraps the same lookup as 0xE7A0 and copies the 24-byte hash array of the entry out; scripts test array membership of specific hashes to classify the location."
}
```
