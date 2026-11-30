---
ns: AUDIO
aliases: ["_RACE_SET_GLOBAL_RUBBER_BANDING"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_SCRIPT_VEHICLE_AUDIO_OVERRIDE

```c
// 0xF79B7B595908D70B
void _SET_SCRIPT_VEHICLE_AUDIO_OVERRIDE(float p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C870",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Sets global DAT_14a4bbf88 = 1 with two floats and pushes id 5 to each 0x88-byte entity entry's +0x3e88 object via callees shared with _PLAY_VEHICLE_HORN_*/_STOP_VEHICLE_HORN; paired with 0xFDDB (p ? this : clear). Neither rubber banding nor update override is shown. | third blind reading agrees: _SET_PLAYER_VEHICLE_AUDIO_OVERRIDE"
}
```
