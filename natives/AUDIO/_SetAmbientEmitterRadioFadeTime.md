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
 "estimate_evidence": "resolves a data object by hash (140194450, as SET_AMBIENT_ZONE_STATE), owner 8; ms < 0 clears (142470730) else sets an int field on its instances (1424700a0); returns found; scripts pass 0 and 2000"
}
```
