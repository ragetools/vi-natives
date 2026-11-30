---
ns: VEHICLE
aliases: ["_SET_HELI_AUTO_HOVER"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_HELI_AVOIDANCE_ENABLED

```c
// 0x214452E3787C9FCD
void _SET_HELI_AVOIDANCE_ENABLED(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A8FBA0",
 "calls": 71,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, bool) -> heli component 0x13 (shared with SET_VEHICLE_DISABLE_HEIGHT_MAP_AVOIDANCE) flag +0x10 bit4 stored inverted, notifies index 4; scripts pass 0 when they disable height-map avoidance and 1 when they re-enable it, beside TASK_HELI_MISSION | third blind reading agrees: _SET_HELI_AVOIDANCE_ENABLED"
}
```
