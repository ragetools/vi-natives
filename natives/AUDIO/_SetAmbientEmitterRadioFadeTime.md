---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_AMBIENT_EMITTER_RADIO_FADE_TIME

```c
// 0x9C96C0E5219EB926
BOOL _SET_AMBIENT_EMITTER_RADIO_FADE_TIME(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF8250",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_SET_AMBIENT_EMITTER_RADIO_FADE_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (emitter hash, int ms) -> bool: ddb type-0 object (140194450), owner 8; int < 0 -> 142470730 clears, else 1424700a0 sets the int field 144c05810 also writes; scripts pass 0 and 2000; emitter family of 0D4C/C7AD; field meaning guessed"
}
```
