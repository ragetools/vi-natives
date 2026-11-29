---
ns: AUDIO
confidence: rage.tools estimate low
---
## _OVERRIDE_VEHICLE_AUDIO_VARIATION

```c
// 0x6508903FCB3FEE66
void _OVERRIDE_VEHICLE_AUDIO_VARIATION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF7050",
 "calls": 22,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_OVERRIDE_VEHICLE_AUDIO_VARIATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144c05b50: vehicle, index < model archetype +0x168 count, entry from the +0x160 list (143775250), seat check (1411f9eb0), applied to the vehicle audio entity (14205f070 -> 140d7c090); scripts always pass 0 during vehicle setup"
}
```
