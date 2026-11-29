---
ns: STREAMING
confidence: rage.tools estimate low
---
## _REMOVE_ASSET_WITH_KEY

```c
// 0xA60E381EC1A27E66
void _REMOVE_ASSET_WITH_KEY(Any* p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04460D70",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STREAMING::_REMOVE_ASSET_WITH_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ptr to 16-byte asset ref, 64-bit key): 142b38be0 then the same id conversion 145335670 and a key mixed with the extra 64-bit value, 142b38190 releases it; shared.cs uses it where 0x87B3 requested (flag 0x8000000) and 0xE42A otherwise; sorts before 0xE42A (X_SUFFIX < X); bracket .._REMOVE_SCENARIO_ASSET"
}
```
