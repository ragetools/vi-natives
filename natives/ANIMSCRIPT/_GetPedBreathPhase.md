---
ns: ANIMSCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_BREATH_PHASE

```c
// 0xFC796020E2D4594F
float _GET_PED_BREATH_PHASE(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x031827A0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Ped component slot 0xd of the entity id at +0x9c -> 0x14529bba0: reads the value tagged 0xF730C9C2 = joaat(\"BreathPhase\") from the attached anim data, else time*rate/30 (inverted on a flag); clamped 0..1, returned as float. Same function feeds the smoothed breathing parameter in 0x14529b8f0"
}
```
