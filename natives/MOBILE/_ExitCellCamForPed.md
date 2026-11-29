---
ns: MOBILE
confidence: rage.tools estimate low
---
## _EXIT_CELL_CAM_FOR_PED

```c
// 0x63F2CFDEDA1DC8D3
void _EXIT_CELL_CAM_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C13070",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MOBILE::_EXIT_CELL_CAM_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> 144c202b0: engine task 0x1cd in the ped's task tree (140a6c470, +0x650) gets +0x130 bit 0 (quit request, 14308fe50); gamemodes calls it when 0xE2EB (task 0x1cd running) is true; the same task feeds the 0x19A0/94DE/82ED/ED52 counters; camera noun is a guess from the phone checks around it"
}
```
