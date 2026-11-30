---
ns: VEHICLE
aliases: ["ALLOW_BOAT_BOOM_TO_ANIMATE"]
confidence: rage.tools estimate low
---
## _ALLOW_BOAT_BOOM_TO_ANIMATE

```c
// 0x07E9C92EEC14D8A4
void _ALLOW_BOAT_BOOM_TO_ANIMATE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7E830",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_ALLOW_BOAT_BOOM_TO_ANIMATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, bool): sets bit 0 of +0x60 of vehicle component 144fe39f0 to the bool; scripts toggle it on boats/airboats (introairboat, bankheistfinale, robbergetawaydriver); GTA V name with matching cells, behaviour only loosely confirmed"
}
```
