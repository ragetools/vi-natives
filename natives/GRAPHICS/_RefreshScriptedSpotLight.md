---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _REFRESH_SCRIPTED_SPOT_LIGHT

```c
// 0x2FAD4E388F044CC2
void _REFRESH_SCRIPTED_SPOT_LIGHT(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C101C0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_REFRESH_SCRIPTED_SPOT_LIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (64-bit key): thunk 142200460 -> 141ab1580 record (pool DAT_14712b5f0, key +0xc18); when byte +0x41 == 1 sets +0xc10 = -1 and +0xc24 = 0; scripts call it every 500 ms after 0x17DD and 0xA199 on the same key; noun follows 0x17DD"
}
```
