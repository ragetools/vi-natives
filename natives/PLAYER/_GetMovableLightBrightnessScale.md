---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_MOVABLE_LIGHT_BRIGHTNESS_SCALE

```c
// 0xB2CAE6886EA68034
float _GET_MOVABLE_LIGHT_BRIGHTNESS_SCALE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500090",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_MOVABLE_LIGHT_BRIGHTNESS_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index) -> float: DAT_14a02d000+0x28 item index*0x90 +0x5C; gamemodes multiplies it with 0x0C1B (+0x58) and shows it *100 as a percent; the property word is a guess"
}
```
