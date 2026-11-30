---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_PICK_UP_ROPE_FOR_HELI

```c
// 0xA8BD90BA1AD47A73
void _REMOVE_PICK_UP_ROPE_FOR_HELI(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D000",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(vehicle) -> heli type +0xFA 5..6, 14388d370 (rope +0xd8 of 144e4f2e0) and clears +0x121 bit 2, like REMOVE_PICK_UP_ROPE_FOR_CARGOBOB (0xB556) without the archetype flag; called on spawned helis in coastguardstealhelis; FOR_HELI sorts after FOR_CARGOBOB"
}
```
