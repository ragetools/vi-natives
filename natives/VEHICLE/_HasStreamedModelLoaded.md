---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _HAS_STREAMED_MODEL_LOADED

```c
// 0x45D0C48719C61BB6
BOOL _HAS_STREAMED_MODEL_LOADED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88310",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_HAS_STREAMED_MODEL_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: 1407957a0 index in table DAT_14a4a03d0 (count +8, 0x48-byte entries), 143119d60 on the u16 at +0x28; the caller waits on it before 0xD726B338CE1546BF (vehicle create task); before _HAS_TRAIN_LOADED"
}
```
