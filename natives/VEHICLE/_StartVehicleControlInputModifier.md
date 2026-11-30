---
ns: VEHICLE
aliases: ["_START_VEHICLE_CONTROL_INPUT"]
confidence: rage.tools estimate low
---
## _START_VEHICLE_CONTROL_INPUT_MODIFIER

```c
// 0xD37DE96EBD7E76AF
void _START_VEHICLE_CONTROL_INPUT_MODIFIER(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03808310",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_START_VEHICLE_CONTROL_INPUT_MODIFIER",
 "estimate_confidence": "low",
 "estimate_evidence": "Same control input component list (+0x9c count, +0xa0 entries of 0x48): finds the entry by id, sets +0x44 active and +0x3c start time from the game timer. Script calls it right after 0x15A3 adds the entry; sorts after ADD, before STOP."
}
```
