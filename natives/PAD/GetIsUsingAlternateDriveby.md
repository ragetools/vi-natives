---
ns: PAD
confidence: rage.tools estimate low
---
## GET_IS_USING_ALTERNATE_DRIVEBY

```c
// 0xECFE09382F8125E7
int GET_IS_USING_ALTERNATE_DRIVEBY();
```

## Return value

## Research
```json
{
 "rva": "0x044FFA40",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PAD::GET_IS_USING_ALTERNATE_DRIVEBY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int: FUN_144517d40 returns +0x0 of the settings struct *DAT_149e25720 whose +0x4 and +0xC are GET_LOCAL_PLAYER_GAMEPAD_AIM_STATE and GET_LOCAL_PLAYER_AIM_STATE; scripts read it with 0x9914 and both aim states into one struct; a GTA V PAD settings getter that sorts in the bracket before 0x9914; which setting is a guess (GET_IS_USING_FPS_THIRD_PERSON_COVER / GET_IS_USING_HOOD_C"
}
```
