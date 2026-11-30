---
ns: DATAFILE
aliases: ["PARSEDDATA_TRY_GET_STRING"]
confidence: rage.tools estimate low
---
## _PARSEDDATA_TRY_GET_HASH

```c
// 0x3D4A679EFA8D90BC
BOOL _PARSEDDATA_TRY_GET_HASH(int p0, int p1, Any* p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03CD5240",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "DATAFILE::_PARSEDDATA_TRY_GET_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "Same lookup, then 140f6c420 copies the 32-bit dword at entry +4 into *out; script wrappers return it as uint (Method_6, Hash(\"val\") reader); hash vs uint not settled"
}
```
