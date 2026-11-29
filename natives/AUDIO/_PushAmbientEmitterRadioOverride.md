---
ns: AUDIO
confidence: rage.tools estimate low
---
## _PUSH_AMBIENT_EMITTER_RADIO_OVERRIDE

```c
// 0x0D4C773BA6E9C6E8
BOOL _PUSH_AMBIENT_EMITTER_RADIO_OVERRIDE(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF7320",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_PUSH_AMBIENT_EMITTER_RADIO_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (emitter hash, settings struct type_C21AE385...) -> bool: hash resolved as a ddb type-0 object (140194450), struct applied by 144c05810 (station/genre, int, bools, owner 8); the same emitter hashes 0xE9F0570E/0x6F500397 get C7AD (0..1 value); 0x334F does the same for an entity; 'push' from the family's estimate"
}
```
