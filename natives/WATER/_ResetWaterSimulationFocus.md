---
ns: WATER
confidence: rage.tools estimate low
---
## _RESET_WATER_SIMULATION_FOCUS

```c
// 0x0FFFB09603F21411
void _RESET_WATER_SIMULATION_FOCUS();
```

## Research
```json
{
 "rva": "0x04A8D9C0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "WATER::_RESET_WATER_SIMULATION_FOCUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> DAT_146dc9b90 = 1, DAT_14a4bc000 = 0: the focus mode 140844af0 reads (1 follows the gameplay camera 145073c10 and grid-rounds it, 2 an entity set by 0x0FFFD09603F21411, 4 a fixed x,y set by 0x0FFFC09603F21411); 03F21411 family (Beaufort scale 0x077EC096, water height 0x0E6AB096); discoverables calls it; bracket RESET_VEHICLE_WHEELS..RETURN_TRAIN_INFO_FROM_HANDLE"
}
```
