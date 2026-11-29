---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_ENTITY_AUDIO_EMITTER_ENABLED

```c
// 0x8A6F13E7CB1538E6
void _SET_ENTITY_AUDIO_EMITTER_ENABLED(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF8930",
 "calls": 9,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_ENTITY_AUDIO_EMITTER_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash, bool) -> 1448755b0: entity component (id DAT_149f14904) item list searched by hash (0 = first) -> 144875630 writes the bool at +0x2d; scripts pass (entity, 0, 0/1) after 0x334F; component identity guessed"
}
```
