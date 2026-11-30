---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _OVERRIDE_ELEVATOR_SPEED

```c
// 0x51F5238905C9A639
void _OVERRIDE_ELEVATOR_SPEED(int elevator, float speed);
```

## Parameters
* **elevator**:
* **speed**:

## Research
```json
{
 "rva": "0x03C1A0B0",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "143c1e120: elevator instance +0xc0 = float; scripts pass 0, 0.001, 0.6 ... 8.0 and reset to 0; the reader of +0xc0 is not traced, so SPEED is a guess. | third blind reading agrees: _OVERRIDE_ELEVATOR_SPEED"
}
```
