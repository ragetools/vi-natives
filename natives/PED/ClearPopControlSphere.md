---
ns: PED
aliases: ["_CLEAR_POPULATION_FOCUS_OVERRIDE"]
confidence: rage.tools exe-behaviour+list
---
## CLEAR_POP_CONTROL_SPHERE

```c
// 0x02A77F5F1904E205
void CLEAR_POP_CONTROL_SPHERE();
```

## Research
```json
{
 "rva": "0x04BC8820",
 "calls": 74,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "no args; 1407e1120(4): if script-priority (4) override is active, clears byte 0x14926abee and priority 0x14926abf0 and recomputes (14275ffc0); its setter 0xC8DA141170B917D8 (vec3, r, r) via 143b6c640 stores pos, zero vel, radius, priority 4 in the population focus that ~25 population/path functions read; scripts call setter with (pos, 20, 20) beside LOAD_SCENE_START_SPHERE and the clear beside IS_"
}
```
