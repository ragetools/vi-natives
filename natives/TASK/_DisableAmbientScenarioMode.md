---
ns: TASK
aliases: ["_DISABLE_AMBIENT_PLAYER_STATE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _DISABLE_AMBIENT_SCENARIO_MODE

```c
// 0x523FF6AA89343261
void _DISABLE_AMBIENT_SCENARIO_MODE();
```

## Research
```json
{
 "rva": "0x0445D2C0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "If bit0 of a mode byte is set, clears it and resets a large state block; twin of 0x1AAE which sets it. Shares callees with scenario natives. Called mid-mission in moneypartyhard. | third blind reading agrees: _DISABLE_AMBIENT_SCENARIO_OVERRIDE"
}
```
