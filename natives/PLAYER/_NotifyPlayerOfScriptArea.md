---
ns: PLAYER
aliases: ["_OVERRIDE_CONTROL_SCHEME_FOR_PLAYER"]
confidence: rage.tools estimate low
---
## _NOTIFY_PLAYER_OF_SCRIPT_AREA

```c
// 0xEE600F22A0657B1F
void _NOTIFY_PLAYER_OF_SCRIPT_AREA(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504150",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_NOTIFY_PLAYER_OF_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "Takes player ped component +0x10c8 object and, when its +0x16bc bit 0x40 is set, applies the value through FUN_14352e820 over pool 0x37 objects; scripts pass a script-area id after GET_SCRIPT_AREA_POSITION."
}
```
