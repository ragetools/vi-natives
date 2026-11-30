---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_VEHICLE_RANDOM_DAMAGE_ENABLED

```c
// 0xD377B03B40FA2AC5
void _SET_VEHICLE_RANDOM_DAMAGE_ENABLED(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x04A94300",
 "calls": 25,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(bool) writes a single global byte read by a vehicle state routine; heist scripts set 1 at mission start and 0 at cleanup; noun guessed | third blind reading agrees: _SET_VEHICLE_RANDOM_TRAFFIC_ENABLED"
}
```
