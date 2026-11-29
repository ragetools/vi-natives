---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_STATIC_AUDIO_VARIABLE

```c
// 0x449EEE1BC16C2223
void _SET_STATIC_AUDIO_VARIABLE(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF94E0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_STATIC_AUDIO_VARIABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, float) -> 145213d30(hash, float, 0), the table of 1D82; scripts pass (0x2461767B, 0) at cleanup; the two natives differ only in how the value cell is read"
}
```
