---
ns: STREAMING
aliases: ["SET_REDUCE_VEHICLE_MODEL_BUDGET"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_REDUCE_VEHICLE_MODEL_BUDGET

```c
// 0x1E41D470FA1C2965
void _SET_REDUCE_VEHICLE_MODEL_BUDGET(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x03CD8AF0",
 "calls": 25,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(bool): stores it at byte +0xd9 of the population/streaming system keyed 0x2b95ea5e, which SET_VEHICLE_POPULATION_BUDGET also reaches (0x1441f8ec0); heist chase/getaway scripts set it to 1. Official GTA V name, signature fits.",
 "estimate": "STREAMING::SET_REDUCE_VEHICLE_MODEL_BUDGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): thunk 0x1441f8ec0 stores it at byte +0xd9 of the system keyed 0x2b95ea5e; scripts toggle it together with SET_FAR_DRAW_VEHICLES and 0x03E1 in chase setups; GTA V STREAMING name sorts inside SET_PED_WALLA_DENSITY..SET_VEHICLE_POPULATION_BUDGET and is untaken, SET_REDUCE_PED_MODEL_BUDGET equally possible"
}
```
