---
ns: GRAPHICS
aliases: ["SET_ADS_CAMERA_OFFSET"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_LIGHT_COLOUR

```c
// 0x35C71FAC24C9D519
void _SET_LIGHT_COLOUR(int light, Vector3 rgb);
```

## Parameters
* **light**:
* **rgb**:

## Research
```json
{
 "rva": "0x045068D0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(light,vec3) -> FUN_144512480: rgb*255+0.5 clamped 0..255, packed RGBA to light entry +0x78, dirty +0x81; gamemodes converts hue/sat/value (func_059C6E) and scales by 1/255 before calling; sorts before _SET_LIGHT_DIRECTION",
 "estimate": "PLAYER::SET_ADS_CAMERA_OFFSET",
 "estimate_confidence": "low"
}
```
