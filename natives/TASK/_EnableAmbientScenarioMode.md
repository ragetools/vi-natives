---
ns: TASK
aliases: ["_ENABLE_AMBIENT_PLAYER_STATE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ENABLE_AMBIENT_SCENARIO_MODE

```c
// 0x1AAE83F90616AE5E
void _ENABLE_AMBIENT_SCENARIO_MODE();
```

## Research
```json
{
 "rva": "0x0445D400",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "If bit0 of the mode byte is clear, sets it and resets the same state block as 0x523F; called at moneypartyhard cleanup right before _SET_SCENARIO_GROUP_ENABLED_HASH. | third blind reading agrees: _ENABLE_AMBIENT_SCENARIO_OVERRIDE"
}
```
