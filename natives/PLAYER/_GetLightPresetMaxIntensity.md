---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_LIGHT_PRESET_MAX_INTENSITY

```c
// 0xF4B208C4B724634B
float _GET_LIGHT_PRESET_MAX_INTENSITY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045003D0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LIGHT_PRESET_MAX_INTENSITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (preset u8) -> float: FUN_1445176c0 = DAT_14a02d000+0x10 table (stride 0x2c0, FUN_14235f890) entry +0x2b0; gamemodes passes it the light preset (0x4433 = light record +0x44) and uses it as the upper bound of 0x1D77FD96640D7676(0x97A1(preset), slider/100, 0.001, this) before 0x30C8 sets the light intensity; records at DAT_14a02d000+0x28 (stride 0x90) are script lights (RGBA +0x78, i"
}
```
