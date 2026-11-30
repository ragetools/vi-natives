---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _CLEAR_PLAYER_MULTIPLIER_OVERRIDE

```c
// 0x8362737567DEB4D1
void _CLEAR_PLAYER_MULTIPLIER_OVERRIDE(int player);
```

## Parameters
* **player**:

## Research
```json
{
 "rva": "0x044FD9B0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(player): local player ped component +0x10A8 float +0xCA4 = 1.0 (reset to neutral multiplier); arcadegamesurvivor and 0xA21D call it at exit with GET_PLAYER_INDEX; which multiplier is unknown | third blind reading agrees: _CLEAR_PLAYER_SCRIPTED_MULTIPLIER"
}
```
