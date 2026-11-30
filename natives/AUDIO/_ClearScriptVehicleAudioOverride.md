---
ns: AUDIO
aliases: ["_RACE_CLEAR_GLOBAL_RUBBER_BANDING"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CLEAR_SCRIPT_VEHICLE_AUDIO_OVERRIDE

```c
// 0xFDDB022B453E91AD
void _CLEAR_SCRIPT_VEHICLE_AUDIO_OVERRIDE();
```

## Research
```json
{
 "rva": "0x04A8C830",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "Clears global DAT_14a4bbf88 (=0, +4 = -1.0f) and re-applies every 0x88-byte entity entry through callees shared with the horn/siren audio natives; called as the else branch of 0xF79B. Audio reading is from callees only. | third blind reading agrees: _CLEAR_PLAYER_VEHICLE_AUDIO_OVERRIDE"
}
```
