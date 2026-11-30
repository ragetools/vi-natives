---
ns: GRAPHICS
aliases: ["_SET_THERMAL_VISION_ACTIVE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_SEETHROUGH

```c
// 0xC9A1158E603136A2
void _SET_SEETHROUGH(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x03C164E0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "143c236b0 starts or stops effect 0x26B87DAC (priority 0x14) through the SET_NIGHTVISION core and stores the state byte; the only caller does if (GET_USINGSEETHROUGH()) this(0), and GET_USINGSEETHROUGH checks the same hash. | adjudicated (new)"
}
```
