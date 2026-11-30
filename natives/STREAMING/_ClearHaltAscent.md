---
ns: STREAMING
aliases: ["_CLEAR_HALT_LONG_PLAYER_SWITCH_STAGE"]
confidence: rage.tools estimate low
---
## _CLEAR_HALT_ASCENT

```c
// 0xD0C1413D14AC9171
void _CLEAR_HALT_ASCENT();
```

## Research
```json
{
 "rva": "0x0445CB70",
 "calls": 10,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_CLEAR_HALT_ASCENT",
 "estimate_confidence": "low",
 "estimate_evidence": "if a switch is in progress and the long-switch manager is active (1476d4a88) clears bit 0x40 of its halt flags 1476d4a90; one of four clears (0x20/0x40/0x80/0x100) like V's ALLOW_PLAYER_SWITCH_*; story000 calls it after 0x444D"
}
```
