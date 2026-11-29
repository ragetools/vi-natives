---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _SET_PARTICLE_FX_NON_LOOPED_EVOLUTION

```c
// 0x0AD4C346F4CD486B
void _SET_PARTICLE_FX_NON_LOOPED_EVOLUTION(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16920",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(evolution name hash, float) -> 142984fb0 appends to an 8-entry pending list (hashes 0x147bbccec, values 0x147bbcd10) consumed by 142984dd0 under the _TRIGGER_PARTICLE_FX_NON_LOOPED_ON_ENTITY(_BONE) cores; script calls it right after a non-looped trigger with (0x3E163046, value); looped twin SET_PARTICLE_FX_LOOPED_EVOLUTION; block unordered, sits after the shipped NON_LOOPED_COLOUR"
}
```
