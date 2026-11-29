---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _REQUEST_ASSET_LOADED_CHECK

```c
// 0x3F61A01D97F4E87F
BOOL _REQUEST_ASSET_LOADED_CHECK(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C11870",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_REQUEST_ASSET_LOADED_CHECK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> BOOL: 1428c0db0 looks the hash up twice in the 1428be600 store (variants 0 and 1) and returns whether both resolve (142895d00 != -1); same asset store as 0x38CD/0xC009/0xBF72/0x96C6 (command queue 142895d80); a check, the REQUEST_ word only follows the bracket"
}
```
