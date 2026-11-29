---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _ASSISTED_MOVEMENT_RESET_STRENGTH

```c
// 0x6E60F4ABE40C58FF
void _ASSISTED_MOVEMENT_RESET_STRENGTH();
```

## Research
```json
{
 "rva": "0x044FCA60",
 "calls": 10,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "local player (DAT_14ab56e38) task 0xE controller +0x5F8: FUN_142784340 writes the default float to both +0x11B0 and +0x11B4, the pair 0x0BA06E2224DE73DF sets; scripts call it after REMOVE_WAYPOINT_RECORDING / USE_WAYPOINT_RECORDING_AS_ASSISTED_MOVEMENT_ROUTE; siblings 0x16D2 (route active +0x1124/+0x11F3), 0x4384/0x99B1 (+0x11B8) share the controller"
}
```
