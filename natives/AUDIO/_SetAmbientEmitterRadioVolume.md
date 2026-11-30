---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_AMBIENT_EMITTER_RADIO_VOLUME

```c
// 0xC7AD452EE867FB7E
BOOL _SET_AMBIENT_EMITTER_RADIO_VOLUME(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF82B0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_SET_AMBIENT_EMITTER_RADIO_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "same lookup; value clamped to 0..1 and set on the instances through SET_AMBIENT_ZONE_STATE's setter; scripts pass 0.5/0.65 for emitters right after overriding them with 0x0D4C"
}
```
