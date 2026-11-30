---
ns: TASK
aliases: ["_RESET_AMBIENT_IN_VOLUME"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _RESET_SCENARIO_POINTS_IN_VOLUME

```c
// 0x2E7A623E6370BD5A
void _RESET_SCENARIO_POINTS_IN_VOLUME(int volume);
```

## Parameters
* **volume**:

## Research
```json
{
 "rva": "0x044613A0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Resolves the volume shape (1415a98f0), runs 1433f4640 on both scenario point lists (clears bit 4 at +0x70 and frees the slot for points inside) and 14201e770(vol,0), the pair 0x6BD9 runs on a sphere; called before VOLUME.DELETE_VOLUME. | third blind reading agrees: _RESET_SCENARIO_POINTS_IN_VOLUME"
}
```
