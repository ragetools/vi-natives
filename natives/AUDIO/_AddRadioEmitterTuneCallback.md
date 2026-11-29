---
ns: AUDIO
confidence: rage.tools estimate low
---
## _ADD_RADIO_EMITTER_TUNE_CALLBACK

```c
// 0x0EBE4BD680AD8903
int _ADD_RADIO_EMITTER_TUNE_CALLBACK(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF0D50",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_ADD_RADIO_EMITTER_TUNE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity,Delegate)->int: as 0x11D6 with callback type 2 (FUN_14591ad50 -> FUN_141c2efb0); registered first of the three on the same prop; bracket 0x162F < x < 0x0918; the event word is a guess"
}
```
