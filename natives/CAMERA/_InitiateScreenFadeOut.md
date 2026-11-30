---
ns: CAMERA
aliases: ["_INVOKE_CAMERA_EFFECT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INITIATE_SCREEN_FADE_OUT

```c
// 0xF9D89F596FC8A650
void _INITIATE_SCREEN_FADE_OUT(int fade_id, int duration_ms, int red, int green, int blue, BOOL flag_a, int flag_b, int fade_type);
```

## Parameters
* **fade_id**:
* **duration_ms**:
* **red**:
* **green**:
* **blue**:
* **flag_a**:
* **flag_b**:
* **fade_type**:

## Research
```json
{
 "rva": "0x03CD38F0",
 "calls": 243,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "Builds a fade request object (duration, rgb, flags) and queues it. Called when screen is not fading out or faded out, e.g. (id,1750,255,255,255,0,0,21); 243 call sites. | third blind reading agrees: _INITIATE_SCREEN_FADE_OUT"
}
```
