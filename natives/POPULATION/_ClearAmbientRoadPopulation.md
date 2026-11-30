---
ns: POPULATION
aliases: ["_SUPPRESS_AMBIENT_VEHICLES_THIS_FRAME"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_AMBIENT_ROAD_POPULATION

```c
// 0xAA022C2DAAC91D0E
void _CLEAR_AMBIENT_ROAD_POPULATION();
```

## Research
```json
{
 "rva": "0x044FD090",
 "calls": 65,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "(): appends {entity 0x1FFFF, flag 1<<56} to the list at 0x147F4B640 that START_PLAYER_TELEPORT also feeds; called beside DISABLE_AMBIENT_ROAD_POPULATION and SET_RANDOM_VEHICLE_DENSITY_MULTIPLIER_THIS_FRAME(0); effect guessed | blind second reading: _CLEAR_AMBIENT_POPULATION_OVERRIDES"
}
```
