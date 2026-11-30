---
ns: VEHICLE
aliases: ["_CLEAR_AMBIENT_POPULATION"]
confidence: rage.tools estimate low
---
## _CLEAR_AMBIENT_VEHICLE_POPULATION

```c
// 0xDDC1721536129101
void _CLEAR_AMBIENT_VEHICLE_POPULATION();
```

## Research
```json
{
 "rva": "0x03CCE090",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "VEHICLE::_CLEAR_AMBIENT_VEHICLE_POPULATION",
 "estimate_confidence": "low",
 "estimate_evidence": "143cea980 sets the one-shot byte 0x1492dfac0 = 1, consumed and cleared elsewhere each frame; the only call is in a worldevents fade handler next to SET_AMBIENT_VEHICLE_RANGE_MULTIPLIER_THIS_FRAME when the multiplier reaches 0."
}
```
